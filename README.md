# Installation
## Nix
If you have nix installed, you can simply clone this repo and run ```nix develop``` to automatically download all the required dependancies.

## Manual
To use this repository you will need an installation of python, as well as mpv (for music preview). Once cloned, you can run the following command to install the necessary dependancies.
```bash
pip install -r requirements.txt
```

# Usage
To use this program, simply use the ```-i``` flag to point it at a directory of songs you would like to sort through.
```bash
python main.py -i ~/Music/ExampleFolder
```

This will display a UI allowing you to pick which of the two songs you would like ranked higher. ```q``` will pick the top song, and ```z``` will pick the bottom song. You can also preview the songs by using either ```[``` and ```]``` or ```o``` and ```m```.

Once you finish sorting, the program will save a file containing the song names and metadata, in order, to the path you provided under the name SORTER_RESULTS.txt.

## Quitting and resuming later
The program makes a complete autosave of your progress every time you choose a song. By default, these will be placed in ```.saves``` in the current working directory. You can exit the sorter at anytime by pressing ```e```. To resume your progress, use the ```--resume``` flag, like so
```bash
python main.py -i ~/Music/ExampleFolder --resume .saves
```

You may also resume from a specific save with the ```--use-save``` flag, like so
```bash
python main.py -i ~/Music/ExampleFolder --use-save .saves/save--5227548579277687678.json
```

## Configuration
You may wish to change the default volume songs are played at. This can be done with the --volume argument.
```bash
python main.py -i ~/Music/ExampleFolder --volume 30
```
