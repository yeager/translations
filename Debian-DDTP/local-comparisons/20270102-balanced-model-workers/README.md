# Offline model scheduling

The shared inference queue had 13 tickets while the existing second server had one. Offline model and long-description workers now use the second server with its shared fair-admission lock and background priority. Malin retains foreground priority. No new server was started. Running jobs were left untouched and will use the new settings on their next invocation. Throughput improvement has not yet been measured.
