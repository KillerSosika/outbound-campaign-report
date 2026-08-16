import csv
import statistics
import sys

def main():
    filename = 'case4_outbound_campaign_hourly.csv'
    
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            rows = list(reader)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)

    if not rows:
        print("Error: CSV file is empty.")
        sys.exit(1)

    talk_times = []
    for row in rows:
        try:
            val = float(row.get('avg_talk_time_sec', 0))
            talk_times.append(val)
        except ValueError:
            continue

    if not talk_times:
        print("Error: No valid 'avg_talk_time_sec' data found.")
        sys.exit(1)

    median_time = statistics.median(talk_times)
    
    print(f"Calculated Median avg_talk_time_sec: {median_time:.2f} seconds\n")
    print("=== Hours with abandon_rate_pct > 3% ===")
    
    for row in rows:
        try:
            abandon_rate = float(row.get('abandon_rate_pct', 0))
            if abandon_rate > 3:
                hour_val = row.get('hour', row.get('Hour', list(row.values())[0]))
                print(f"Hour: {hour_val} | Abandon Rate: {abandon_rate}%")
        except ValueError:
            continue

    print("\n=== Hours with avg_talk_time_sec deviating > 40% from median ===")
    
    for row in rows:
        try:
            talk_time = float(row.get('avg_talk_time_sec', 0))
            deviation = abs(talk_time - median_time) / median_time
            if deviation > 0.40:
                hour_val = row.get('hour', row.get('Hour', list(row.values())[0]))
                print(f"Hour: {hour_val} | Talk Time: {talk_time}s | Deviation: {deviation*100:.2f}%")
        except ValueError:
            continue
        except ZeroDivisionError:
            continue

if __name__ == "__main__":
    main()