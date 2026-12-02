import argparse
import os
import subprocess
import numbers
from sort import MergeSort, get_track_info
import random

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-i",
                        help = "Input folder to search resursivly for songs",
                        type = str,
                        default = ".",
                        required = False)
    parser.add_argument("-s",
                        help = "Directory to save the in-progress save file to",
                        type = str,
                        default = ".saves",
                        required = False)
    parser.add_argument("-o",
                        help = "File to save the output results to",
                        type = str,
                        default = "",
                        required = False)
    parser.add_argument("--use-save",
                        help = "Recovery save file to use",
                        type = str,
                        default = "",
                        required = False)
    parser.add_argument("--resume",
                        help = "Saves folder to recover from",
                        default = "",
                        required = False)
    parser.add_argument("--volume",
                        help = "Volume to pass to mpv",
                        type = str,
                        default = "50",
                        required = False)
    global args
    args = parser.parse_args()
    
    print("Using args:")
    for arg in vars(args):
        print("    " + arg + " = " + getattr(args, arg))

    sorter = None
    if args.resume != "":
        max_mtime = 0
        max_filepath = ""
        for dirname,subdirs,files in os.walk(args.resume):
            for fname in files:
                full_path = os.path.join(dirname, fname)
                mtime = os.stat(full_path).st_mtime
                if mtime > max_mtime:
                    max_mtime = mtime
                    max_dir = dirname
                    max_file = fname
                    max_filepath = full_path
        args.use_save = max_filepath
    
    if args.use_save == "":
        files = get_all_files(args.i)

        if len(files) == 0:
            print("Error: there were no valid files found!\n    Valid file extensions are .wav, .mp3, .flac, .m4a, .ogg")
            exit(1)
        
        #files = [432, 1, 3, 12, 4, 5, 2, 4, 87, 9, 98, 100]
        random.shuffle(files)
        #sorter = MergeSort(args, [432, 1, 3, 12, 4, 5, 2, 4, 87, 9, 98, 100])
        sorter = MergeSort(args, files)
        sorter.start()
    else:
        sorter = MergeSort.recover_from_save(args)
        print("Using saves from " + args.use_save)
        sorter.start()

    results = sorter.get_results()
        
    #results = merge_sort(files)
    results_full_info = []
    
    print("Finished sorting! Results:")
    #print(results)

    results_filename = os.path.join(args.i, "SORTER_RESULTS.txt") if args.o == "" else args.o
    with(open(results_filename, "w")) as file:
        for i in range(len(results)):
            result = results[i]
            info = get_track_info(str(result))
            results_full_info.append(info)
            print("  " + str(i+1) + ".  " + info["title"])
            file.write(info["title"] + "\n    " + str(result) + "\n")

    print("Wrote results to " + results_filename)

def get_all_files(start_path: str) -> list[str]:
    print("Discovering valid files in " + start_path)
    discovered_files = []
    for root, dirs, files in os.walk(start_path, followlinks=True):
        for file in files:
            current_path = os.path.join(root, file)

            if is_file_valid(current_path):
                discovered_files.append(current_path)

    return discovered_files

def is_file_valid(current_path: str) -> bool:
    if not os.path.isfile(current_path):
        return False

    valid_extensions = [".wav", ".mp3", ".flac", ".m4a", ".ogg"]
    valid = False
    for ext in valid_extensions:
        if current_path.endswith(ext):
            valid = True
            break

    return valid

if __name__ == "__main__":
    main()
