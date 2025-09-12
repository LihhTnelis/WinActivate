import subprocess
result = subprocess.run(['powershell', '-Command', 'irm https://get.activated.win | iex'], capture_output=True, text=True)
print(result.stdout.strip())