# Pokémon CLI Adventure

Welcome to the Pokémon CLI Adventure game! This is a simple, text-based game where you can become a Pokémon trainer, catch Pokémon, and build your team right from your terminal.

## Features

*   Start your journey by choosing one of the classic starter Pokémon: Bulbasaur, Charmander, or Squirtle.
*   Explore the wild and encounter random Pokémon from a pool of 1000.
*   Try your luck at catching wild Pokémon to add them to your team (up to 6).
*   View your current collection of Pokémon.
*   Export your team to a beautifully styled HTML file to view in your browser.

## Getting Started

### Prerequisites

Before you can play, you need to have Python installed on your system. You will also need the `requests` library to fetch Pokémon data from the public PokéAPI.

You can install the required library by running the following command in your terminal:

```bash
pip install -r requirements.txt
```

### How to Play

1.  **Run the game**: Open your terminal or command prompt, navigate to the project directory, and run the main game file:

    ```bash
    python pokemon.py
    ```

2.  **Start Your Adventure**: The game will prompt you for your name and then ask you to choose a starter Pokémon.

3.  **Catch 'em All!**: From the main menu, select the option to "Search for Pokémon". You'll encounter wild Pokémon and have the choice to either try and catch them or flee. Build up your team of up to six Pokémon!

4.  **Export and View Your Team**: Once you have captured some Pokémon, choose option `4` from the main menu to "Export Team to HTML". This will create a file named `pokemon_team.html` in the same directory.

5.  **View in Browser**: To see your team, open the `pokemon_team.html` file in any web browser. For the best experience, if you are using a code editor like VS Code, you can use an extension like **Live Server** to open the file. Just right-click on `pokemon_team.html` and select "Open with Live Server". This will open a local web server to display your Pokémon team in a stylish card format.