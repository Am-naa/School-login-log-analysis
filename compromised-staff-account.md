
Roles: School IT/admin coordinates the response and handles access; school administration assesses impact to records and operations.

First five steps:

1.  School IT/admin records the report time, affected account, and reporter.
2.  School IT/admin secures the affected account and arranges a password reset; avoid relying on the shared admin account to identify who acted.
3.  School IT/admin runs the checker on the available auth.log, preserves the original log and output, and notes that it reports failed-password counts by IP only.
4.  “School IT/admin manually reviews the available auth.log for a successful login from an IP that had repeated failed logins, if successful-login entries are present; treat a match as a lead to investigate, not proof of compromise.” 
5.  School administration and IT/admin assess possible exposure or changes to records and document follow-up.

Evidence to keep: Original authentication logs; the log-checker output; timeline of reported and response events; relevant access or change records from the staff file server and school management system; notes of actions taken.

Who to notify: School IT/admin and school administration. School administration should coordinate any further notification if records may have been exposed or altered.

Log-checker check: It can count Failed password entries with IPv4 addresses and flag an IP with five or more failures. This is a lead for review, not proof of compromise; it does not identify a person or confirm successful access.
