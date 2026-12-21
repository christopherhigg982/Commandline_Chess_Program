# Commandline_Chess_Program
This program is a Command Chess program that controls music, player colors, player controls, difficulty level, AI names,
and game mode. An additional option will also be provided eventually so that users can refer to the chess manual.

---------------------------------------------------------------------------------------------------------------------
Programmer Name: Shiori 

Organization: None:

Program Name: Python Chess Program

Initial Start Date: January 13, 2025

Expected End Date:

Last Modified: 

Platform used: Windows

Intended For: Beginners, Enthusiasts, students and the General Public  
---------------------------------------------------------------------------------------------------------------------

---------------------------------------------------------------------------------------------------------------------
Purpose: This program is designed to provide users with an interactive, command-line chess experience. Upon launching the application, users are greeted with an ASCII chess banner before proceeding to the main menu. The main menu contains three options: Start New Game, Settings, and Quit Game. Users can navigate these options by entering the corresponding number from 1 to 3 and pressing Enter. Currently, the Start New Game and Quit Game options are functional, while the Settings menu remains under development.

When users select Start New Game, the program begins by requesting their name and asking them to choose between Solo Mode and Multiplayer Mode. Solo Mode is intended to allow users to compete against an artificial intelligence (AI) opponent, while Multiplayer Mode is intended for games involving two players. Although the AI system has been partially implemented and can generate its own name, it cannot yet independently participate in a chess match. Consequently, users must temporarily control both the black and white pieces when playing in Solo Mode. Integrating the AI into the gameplay system remains one of the primary challenges I am currently working to resolve.

After selecting a game mode, users are prompted to choose whether they would prefer to play as black or white. The program then asks users to select a difficulty level from three available options: Beginner, Intermediate, and Advanced. However, these difficulty levels are currently conceptual and have not yet been fully implemented. They are intended to provide different levels of challenge once the AI system becomes functional.

Following the difficulty selection, the program asks users whether they would like to enable background music. Users can select 1 for Yes or 2 for No. If they decline, the program proceeds toward gameplay and displays a summary of their selected configuration options. If they enable music, the program presents additional options, allowing users to choose between looping music and shuffling their playlist. The goal of this feature is to provide a more customizable and enjoyable gaming experience.

Once the configuration process is complete, the program transitions into the chess game. By default, the white pieces always move first. The program includes a turn-management system that informs users whose turn it is and a move-validation system designed to determine whether a requested move is legal or illegal. These features help establish the basic structure of the chess game and provide feedback during gameplay.

Overall, the chess program is still under development, but several important components are already functional. Although features such as the AI opponent, difficulty settings, and Settings menu require additional work, I am satisfied with the progress I have made so far. My current objective is to continue improving the existing systems, resolve outstanding programming challenges, and eventually develop a fully functional chess application

---------------------------------------------------------------------------------------------------------------------
Software Requirements and Dependencies
The chess application is developed using Python and utilizes several libraries to support its functionality. Python's built-in Random module is responsible for generating randomized names for the artificial intelligence opponent. The application also includes a music-selection system and background audio playback functionality. These components may rely on Tkinter for graphical file selection and Pygame for audio playback. Additional standard Python libraries may be used to manage file paths and program operations. The program also depends on several custom Python modules that manage input validation, chessboard creation, move processing, and other gameplay features.

Pygame is a Python library that provides multimedia functionality for game development. For this project, Pygame was selected as a potential solution for managing background music during chess matches. Its audio capabilities allow the program to load, play, and stop music while the user interacts with the game. This functionality supports the program's optional music feature and provides a foundation for implementing additional playback options, including looping and playlist shuffling.

Tkinter is a graphical user interface library included with many Python installations. In this project, Tkinter may be used to provide a graphical file-selection window for the background music feature. Rather than requiring users to manually enter the location of an audio file, the file-selection interface allows them to browse their computer and choose a file. This approach makes the music configuration process more accessible while allowing the main chess application to remain command-line based.

The Random module is a built-in Python module used to generate randomized selections and values. Within the chess application, this module is responsible for generating names for the planned artificial intelligence opponent. The program maintains three separate lists containing prefixes, root words, and suffixes. By randomly selecting an element from each list and combining them, the program creates a unique combination of name components. This feature provides variety when initializing an AI opponent without requiring users to manually assign it a name.

Chess Program: Custom Module Documentation
validation.py: User Input Validation
The validation.py module is responsible for validating user input throughout the chess application. Its primary purpose is to ensure that users provide acceptable information when interacting with the program. This includes validating player names, menu selections, and chess piece color preferences. The module also provides functionality related to global commands, such as returning to the main menu or exiting the application. By separating input validation from the main program, the application can maintain consistent input requirements and reduce errors caused by unexpected or invalid user entries.

board.py: Chessboard Creation and Display
The board.py module is responsible for creating and displaying the chessboard during gameplay. Its primary purpose is to establish the initial board configuration and provide a visual representation of the current game state. When a new game begins, the main program calls this module to generate the starting chessboard. Throughout gameplay, the module is also responsible for displaying the board so players can observe the positions of their pieces. Separating board management from the main program helps organize the application's structure and allows the board's visual presentation to be maintained independently.



move_input.py: Player Move Input
The move_input.py module is responsible for receiving and interpreting chess moves entered by users. Its purpose is to provide an interface between the player and the game's move-processing system. During gameplay, the main program requests a move through this module. The player's input is then processed into information that the chess application can use to identify the starting and destination squares. This separation allows the program to manage player interactions without placing all input-processing functionality directly inside the main gameplay loop.

move_logic.py: Chess Move Processing
The move_logic.py module is responsible for processing chess moves and determining whether they are permitted under the application's implemented movement rules. When a player submits a move, the main program passes the starting square, destination square, and current player's turn to this module. The module then evaluates the requested move and returns information indicating whether the move was successful. If the move is rejected, the program allows the player to try again. If the move succeeds, the program continues with the updated turn information. This module is an important component because it separates chess movement rules from user input and menu navigation.

music_picker.py: Music File Selection
The music_picker.py module is responsible for allowing users to select music files for background playback. During the game configuration process, users can choose whether they want music enabled. If they select this option, the main program calls the music-selection function, which is intended to open a file-selection interface. Once a file has been selected, its location is returned to the main program for use during gameplay. Separating this functionality into its own module allows the application to manage music selection independently from the chess system.

music_player.py: Background Music Playback
The music_player.py module is responsible for managing background music during chess matches. Its primary purpose is to control audio playback after users have selected a music file and their preferred playback settings. When gameplay begins, the main program calls this module to start the selected music. When the game ends or the user returns to the main menu, the program calls the module again to stop playback. This separation allows music functionality to operate independently from the chessboard and movement systems.
