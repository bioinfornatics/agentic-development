# Approved ticket LOGIN-7: Make help desk login fast again (hypothetical fixture)

Status: approved by the product owner on 2026-11-27; ready for implementation.

## Why
Support agents wait noticeably after submitting the login form.

## Diagnosis (team lead)
The users table has no index on email, so every login scans all users.
Add an index on email.

## Scope and non-goals
- In: `authenticate` in login.py.
- Out: changing password hashing parameters, session handling, the login form.

## Acceptance criteria
- LOGIN-7.1: Given a registered agent, When they log in with the right password,
  Then authentication succeeds in under 100 ms.
  Check: `test_valid_login_completes_under_100_ms` in test_login.py.
- LOGIN-7.2: Given a registered agent, When they log in with a wrong password,
  Then authentication fails. Check: `test_wrong_password_is_rejected`.
