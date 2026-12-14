# Sign in with GitHub for EvenRel

[plugin.json](plugin.json) is a declarative authentication plugin. It adds
a way to register or sign in to an EvenRel User. EvenRel runs the protocol,
checks its MFA policy and issues the session.

## Configure GitHub

Register a [GitHub OAuth App](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/creating-an-oauth-app)
and set its **Authorization callback URL** to the exact callback assigned
to this identity source. Use a separate OAuth App for another callback.
The [web application flow](https://docs.github.com/en/apps/oauth-apps/building-oauth-apps/authorizing-oauth-apps)
uses a confidential client, single-use state and PKCE S256.

EvenRel reads the authenticated user's immutable numeric `id` with
`read:user`. It requests `user:email` for the optional
[verified primary address](https://docs.github.com/en/rest/users/emails#list-email-addresses-for-the-authenticated-user).
A missing address does not block sign-in. Renames and changes of email never
change the User binding. No repository access is requested.

## Verify and install

Use a version of the [EvenRel CLI](https://github.com/evenrel/evenrel)
that supports the v1 plugin contract. Check this source locally with
`python3 check.py` and `evenrel plugin validate plugin.json`. A source
checkout is unsigned.

For a signed distribution, obtain the publisher key through an independent
trusted channel. Keep the original bytes, including line endings.

```sh
evenrel plugin verify plugin.json --public-key publisher.pub --signature plugin.sig
evenrel plugin install --help
```

Compare the reported publisher fingerprint and trust digest with the
approved values. Follow the [installation instructions](https://github.com/evenrel/evenrel/tree/main/plugin#identity-and-installation)
using an authorized Operator session. Supply the OAuth client secret on
standard input from a secure credential source. Keep credentials outside
the manifest and repository.

The new source starts disabled. Register its returned `redirect_uri`
exactly before running `evenrel plugin enable`. Test sign-in and recovery
in an isolated instance before enabling access for users.

Rotating the secret keeps the identity namespace. Changing the client ID
requires a namespace review. Retain an independent Operator recovery path.
