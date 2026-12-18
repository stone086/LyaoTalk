# Registration invitations

Keep Prosody's `allow_registration = false`. Run `alembic upgrade head` for the API database before enabling invitations. Configure the API and restart it with:

```dotenv
XMPP_REGISTRATION_ENABLED=true
XMPP_REGISTRATION_INVITE_ONLY=true
XMPP_INVITER_JIDS=["member@example.org"]
```

Use the exact JIDs of enabled accounts. Only listed accounts can generate invitations in account settings. Invitees paste the code into the login page when registering. Codes expire after 24 hours and apply to the issuer's XMPP domain. Removing an issuer from the list invalidates their outstanding invitations while they are removed.

The API consumes a code before calling Prosody so an interrupted or ambiguous registration cannot replay the code. If the account was not created, the member can issue a new invitation. Set `XMPP_REGISTRATION_ENABLED=false` to disable both account registration and issuing invitations.
