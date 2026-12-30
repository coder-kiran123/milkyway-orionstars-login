# Milky Way and Orion Stars agent login

Python code that logs in to the Milky Way and Orion Stars agent portals.
You need Python 3 and your own agent account for each game. Player accounts will not work.

## Try it

    python3 -m venv venv
    source venv/bin/activate        # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    python test_login.py

Choose a game and enter your agent username and password. The script does not save them.

## Use it in your own code

    from game_login import MilkyWayAPI, OrionStarsAPI

    api = MilkyWayAPI("your_agent_username", "your_agent_password")
    ok, message = api.test_connection()

`OrionStarsAPI` works the same way. If your portal address is different, add
`base_url="https://your-portal-address"`.

## Before you use it

- The same classes can also create players, add and withdraw credits, and reset
  passwords. Those calls change real accounts, so test with a small amount.
- The code reads the login CAPTCHA automatically. Check that your portal's rules
  allow automated logins.
- HTTPS certificate checking is turned off (`verify = False` in `milkyway.py`),
  so only use it on a network you trust.
- Never put your password in code that you share.

## Common errors

- **Wrong username or password**: check that you are using the agent login.
- **Account bound to a specific IP**: your account only allows logins from one IP address.
- **CAPTCHA wrong**: it already tried 4 times; run it again.
