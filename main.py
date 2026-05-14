import asyncio
import threading
import time
from src.data_provider import BinanceDataProvider
from src.analytics import AnalyticsEngine
from src.signals import SignalGenerator
from src.telegram_client import TelegramBot
from src.utils import load_config, save_config, get_stats, save_stats
from app import app, stop_event

async def bot_loop():
    print("Bot loop started.")
    data_provider = BinanceDataProvider()
    analytics = AnalyticsEngine()
    generator = SignalGenerator(analytics)

    telegram_bot = None

    while not stop_event.is_set():
        config = load_config()

        # 1. Инициализация Telegram (всегда активна)
        config_api_id = config.get('api_id')
        try:
            config_api_id = int(config_api_id) if config_api_id else None
        except ValueError:
            config_api_id = None

        if telegram_bot is None or telegram_bot.api_id != config_api_id:
            if config_api_id and config.get('api_hash') and config.get('phone'):
                try:
                    if telegram_bot:
                        await telegram_bot.disconnect()

                    telegram_bot = TelegramBot(
                        config_api_id,
                        config['api_hash'],
                        config['phone']
                    )
                    await telegram_bot.connect()
                    print("Telegram client initialized.")
                except Exception as e:
                    print(f"Failed to init Telegram: {e}")
                    telegram_bot = None

        # 2. Обработка команд авторизации
        auth_command = config.get('auth_command')
        if auth_command and telegram_bot:
            # Запрашиваем код только если НЕ авторизованы
            if auth_command == 'send_code' and not telegram_bot.is_authorized:
                try:
                    print("Requesting code...")
                    phone_code_hash = await telegram_bot.send_code()
                    config['phone_code_hash'] = phone_code_hash
                    config['auth_command'] = None
                    save_config(config)
                    print("Code requested from Telegram.")
                except Exception as auth_err:
                    print(f"Auth error (send_code): {auth_err}")
                    config['auth_command'] = None
                    save_config(config)

            # Подтверждаем код
            elif auth_command == 'verify_code' and not telegram_bot.is_authorized:
                try:
                    print("Verifying code...")
                    success = await telegram_bot.login(
                        config.get('pending_code'),
                        config.get('phone_code_hash'),
                        password=config.get('pending_password')
                    )
                    print(f"Login success: {success}")
                except Exception as auth_err:
                    print(f"Auth error (verify_code): {auth_err}")
                finally:
                    config['auth_command'] = None
                    config['pending_code'] = None
                    config['pending_password'] = None
                    save_config(config)

            # Если команда пришла, но мы уже в системе — просто сбрасываем её
            else:
                config['auth_command'] = None
                save_config(config)

        # 3. Проверка статуса работы (кнопка Start/Stop)
        if not config.get('is_running'):
            await asyncio.sleep(5)
            continue
        

        # 4. Твой оригинальный торговый движок
        if telegram_bot and telegram_bot.is_authorized:
            try:
                symbols = data_provider.get_futures_symbols()
                stats = get_stats()
                stats['symbols_scanned'] = len(symbols)
                save_stats(stats)

                # Сканируем первые 50 символов как в твоем оригинале
                for symbol in symbols[:50]:
                    if stop_event.is_set(): break
                    if not load_config().get('is_running'): break

                    try:
                        klines = data_provider.get_klines(symbol)
                        trades = data_provider.get_recent_trades(symbol)

                        signal = generator.check_signals(
                            symbol, klines, trades,
                            min_profit_pct=config.get('min_profit', 30.0),
                            min_confidence=config.get('min_confidence', 60.0)
                        )

                        if signal:
                            print(f"Signal found for {symbol}: {signal['direction']}")
                            await telegram_bot.send_signal(config['channel_id'], signal['text'])

                            # Обновляем статистику сигналов
                            stats = get_stats()
                            stats['signals_sent'] += 1
                            stats['last_signal'] = f"{symbol} {signal['direction']} @ {signal['entry']}"
                            save_stats(stats)
                    except Exception as sym_err:
                        print(f"Error scanning {symbol}: {sym_err}")

                    await asyncio.sleep(1) # Твоя пауза для Binance API
            except Exception as e:
                print(f"Error in scanning loop: {e}")

        await asyncio.sleep(10)

def run_bot():
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(bot_loop())

if __name__ == '__main__':
    # Запуск бота в отдельном потоке
    bot_thread = threading.Thread(target=run_bot, daemon=True)
    bot_thread.start()

    # Запуск веб-сервера
    print("Starting web server...")
    app.run(host='0.0.0.0', port=5000)