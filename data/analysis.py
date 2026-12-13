import pandas as pd

# 1. Загружаем данные из папки data
df = pd.read_csv('data/funnel_data.csv')

# 2. Считаем общую конверсию (Connected / Всего заявок)
total_applications = len(df)
connected = len(df[df['status'] == 'Connected'])
overall_conversion = (connected / total_applications) * 100

print("=== ОБЩИЕ МЕТРИКИ ===")
print(f"Всего заявок: {total_applications}")
print(f"Успешно подключено: {connected}")
print(f"Общая конверсия: {overall_conversion:.2f}%\n")

# 3. Считаем конверсию по каждому источнику (App Store, Website, Referral)
print("=== КОНВЕРСИЯ ПО ИСТОЧНИКАМ ===")
source_stats = df.groupby('source').agg(
    total=('driver_id', 'count'),
    connected=('status', lambda x: (x == 'Connected').sum())
)
source_stats['conversion_rate_%'] = (source_stats['connected'] / source_stats['total']) * 100
print(source_stats, "\n")

# 4. Считаем среднее время до подключения (только для успешных)
avg_time = df[df['status'] == 'Connected']['days_to_connect'].mean()
print("=== ВРЕМЯ ПОДКЛЮЧЕНИЯ ===")
print(f"Среднее время подключения: {avg_time:.2f} дней")
