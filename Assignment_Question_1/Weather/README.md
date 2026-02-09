Input Validation
You can use this tool to get the weather for just one city or for multiple cities at the same time.
On Windows CMD, use double quotes: "New York"

On Mac/Linux terminals or PowerShell, you can use either single 'New York' or double quotes "New York".

If you accidentally enter a city name that doesn’t exist or is misspelled, the tool will let you know which city was not found, but it will still show results for the other valid cities.

Also, if you don’t provide any city names, the tool will remind you to enter at least one.

Examples:
To check the weather for a single city:
python main.py London
To check multiple cities in one go:
- python main.py London Tokyo "New York"