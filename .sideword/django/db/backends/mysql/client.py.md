---
style: plain
---

## DatabaseClient.settings_to_cmd_args_env#assign:charset/arg:'charset' {post}
Seems to be no good way to set sql_mode with CLI.

## DatabaseClient.settings_to_cmd_args_env#if:password/assign:env {lead}
The MYSQL_PWD environment variable usage is discouraged per
MySQL's documentation due to the possibility of exposure through
`ps` on old Unix flavors but --password suffers from the same
flaw on even more systems. Usage of an environment variable also
prevents password exposure if the subprocess.run(check=True) call
raises a CalledProcessError since the string representation of
the latter includes all of the provided `args`.
