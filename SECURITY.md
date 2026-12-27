# Security

## Reporting a problem

If you find a security issue, please do not put exploit details, secrets, or
personal data in a public issue. Open a short issue saying you have a security
report and how to reach you, or contact me through my GitHub profile, and I
will take it from there.

## Supported versions

This is a small personal project. Only the latest code on the `main` branch
is supported.

## Good practice when running it

- Keep real credentials in environment variables or a local `.env` file.
  The `.env.example` file, where present, contains placeholders only.
- Never commit `.env` files, private keys, or tokens. The `.gitignore`
  covers the usual names, but check `git status` before you push anyway.
- If a secret ever lands in a commit, rotate it. Deleting the file in a
  later commit does not unpublish it.
