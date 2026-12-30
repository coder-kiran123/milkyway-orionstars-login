"""Check that your agent login works. Only logs in and opens the account list."""
from getpass import getpass
from game_login import MilkyWayAPI, OrionStarsAPI

GAMES = {'1': ('Milky Way', MilkyWayAPI), '2': ('Orion Stars', OrionStarsAPI)}


def main():
    choice = input('1 = Milky Way, 2 = Orion Stars: ').strip()
    if choice not in GAMES:
        print('Please enter 1 or 2.')
        return
    name, api_class = GAMES[choice]
    username = input(f'{name} agent username: ')
    password = getpass(f'{name} agent password (hidden): ')
    ok, message = api_class(username, password).test_connection()
    print('OK:' if ok else 'FAILED:', message)


if __name__ == '__main__':
    main()
