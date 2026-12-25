### Check the number of lines

Command: '[System.IO.File]::ReadAllLines(".\auth.log").Length'

Output: '200'

Finding: The generated sample auth.log contains 200 lines.

### Check the Number of Failed Attempts

Command: `(Select-String -Path auth.log -Pattern "Failed password").Count

Output: '10'

Finding: Checked the log for number of failed attempts,which turn out 10 times from 198.51.100.23

### Check Accepted passwords or attempts

Command: (Select-String -Path auth.log -Pattern "Accepteded password").Count

Otput: '190'

Finding: Checked the log file for overall accepted passwords

### Check the brute-force IP's lines number

Command: Select-String -Path auth.log -Pattern "Failed password" | Select-Object LineNumber, Line

Output: LineNumber 80 to 89 

Finding: Line number 80 to 89 contains brute-force IP failed password attempts from user guest

### Check the IP failing (The actual break-in evidence)

Command: Select-String -Path auth.log -Pattern "Failed password" |
 ForEach-Object { ($_.Line -split "from ")[1].Split(" ")[0] } |
 Group-Object | Sort-Object Count -Descending

Output: Count 10 , Name 198.51.100.23 , Group {198.51.100.23,198.51.100.23,198.51.100.23...}
Finding: The authentication log contains repeated failed password attempts from [IP 198.51.100.23], which appeared [10]times during the reviewed period. This pattern may indicate repeated login attempts, but failed attempts alone do not confirm a successful break-in.   

### Checked for whether that IP ever succeeded

Command: Select-String -Path auth.log -Pattern "Accepted password" |
 Select-String -Pattern "198.51.100.23"

Output: Nothing printed

Finding: The burst was only attempts,break-in with this IP never succeeded 

### Checked the Unusual or unfamiliar IP which succeeded

Command: Select-String -Path auth.log -Pattern "Accepted password" |
 ForEach-Object { ($_.Line -split "from ")[1].Split(" ")[0] } |
 Group-Object | Sort-Object Count 

Output: Count  Name           Group
            1  203.0.113.77   {203.0.113.77} 
           62  192.0.2.10     {192.0.2.10, 192.0.2.10, 192.0.2.10...}
           63  192.0.2.12     {192.0.2.12, 192.0.2.12, 192.0.2.12...}
           64  192.0.2.11     {192.0.2.11, 192.0.2.11, 192.0.2.11...}

Finding:  Successful password logins were recorded from 203.113.77 [1] time in the reviewed log. This address is [unfamiliar] based on the expected users and locations. The log entries show successful authentication, but that alone does not establish unauthorized access. Check the associated timestamps and accounts against known activity; if the login is unexpected than that could be possible threat ,and the exact log line for thid successful login is  **Dec 24 09:30:00 school-server sshd[6288]: Accepted password for admin from 203.0.113.77 port 50100 ssh2** 


### Saving the evidence

Command: Select-String -Path auth.log -Pattern "Failed password" > failed-lines.txt

Output: auth.log:80:Dec 24 09:20:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50080 ssh2
auth.log:81:Dec 24 09:21:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50081 ssh2
auth.log:82:Dec 24 09:22:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50082 ssh2
auth.log:83:Dec 24 09:23:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50083 ssh2
auth.log:84:Dec 24 09:24:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50084 ssh2
auth.log:85:Dec 24 09:25:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50085 ssh2
auth.log:86:Dec 24 09:26:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50086 ssh2
auth.log:87:Dec 24 09:27:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50087 ssh2
auth.log:88:Dec 24 09:28:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50088 ssh2
auth.log:89:Dec 24 09:29:00 school-server sshd[6288]: Failed password for invalid user guest from 198.51.100.23 
port 50089 ssh2

Finding: The record for brute-force IP is saved in failed-lines.txt file + also shown in output above