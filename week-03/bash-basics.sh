#!/usr/bin/env bash
# 1. Variables
name="Mubashir"
week=3
echo "Hello $name, this is week $week"

# 2. Command output into a variable
today=$(date '+%A %d %B')
echo "Today is $today"

# 3. If / else
disk=$(df / --output=pcent | tail -1 | tr -dc '0-9')
if [ "$disk" -ge 80 ]; then
  echo "Disk is getting full: ${disk}%"
else
  echo "Disk is fine: ${disk}%"
fi

# 4. For loop over a list
for svc in ssh nginx vsftpd; do
  echo "Checking $svc ..."
done

# 5. Function with an argument
greet() {
  echo "Function says hi to $1"
}
greet "DPO mentor"
