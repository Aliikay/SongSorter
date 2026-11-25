import argparse
import os
import subprocess
import numbers
from pydub.utils import mediainfo
import jsonpickle
import time

class MergeSort:
    def __init__(self, args = None, items = None, state = None):
        self.args = args
        if state is None:
            self.state = MergeSortState(args, items)
        else:
            self.state = state
        #self.state.split_items()

    def iterate(self):
        pass

    def sorted(self) -> bool:
        for item in self.state.items:
            if type(item) == list:
                return False

        return True

    def start(self):
        self.state.sort()

    def get_results(self):
        return self.state.items

    def recover_from_save(save):
        if not os.path.isfile(save):
            print("Fatal error: the save path \"" + save + "\" does not exist!")
            exit(-1)

        with open(save, "r") as file:
            return MergeSort(state=jsonpickle.decode(file.read()))

class MergeSortState:
    def __init__(self, args, items):
        self.args = args
        self.items = items

        # State
        self.n = None
        self.currSize = None
        self.leftStart = None
        self.mid = None
        self.rightEnd = None

        self.mergeState = None

    class MergeState:
        def __init__(self, arr, left, mid, right):
            self.n1 = mid - left + 1
            self.n2 = right - mid

            # Create temporary lists 
            # for left and right subarrays
            self.arr1 = arr[left:left + self.n1]
            self.arr2 = arr[mid + 1:mid + 1 + self.n2]

            self.i = 0    
            self.j = 0    
            self.k = left 
    
    def split_items(self):
        # Split items into a list
        new_items = []
        for item in self.items:
            new_items.append([item])

        self.items = new_items

    # Helper function to merge two sorted portions of the list
    def merge(self, arr, left, mid, right):
        # Merge the temp lists back into arr
        while self.mergeState.i < self.mergeState.n1 and self.mergeState.j < self.mergeState.n2:
            comparison = self.compare(self.mergeState.arr1[self.mergeState.i], self.mergeState.arr2[self.mergeState.j])
            if comparison < 0:
                arr[self.mergeState.k] = self.mergeState.arr1[self.mergeState.i]
                self.mergeState.i += 1
            else:
                arr[self.mergeState.k] = self.mergeState.arr2[self.mergeState.j]
                self.mergeState.j += 1
            self.mergeState.k += 1
            
            self.save()

        # Copy remaining elements of arr1[] if any
        while self.mergeState.i < self.mergeState.n1:
            arr[self.mergeState.k] = self.mergeState.arr1[self.mergeState.i]
            self.mergeState.i += 1
            self.mergeState.k += 1

        # Copy remaining elements of arr2[] if any
        while self.mergeState.j < self.mergeState.n2:
            arr[self.mergeState.k] = self.mergeState.arr2[self.mergeState.j]
            self.mergeState.j += 1
            self.mergeState.k += 1

    def compare(self, a, b):
        print("Comparing " + str(a) + " to " + str(b))
        if isinstance(a, numbers.Number):
            if a < b:
                return -1
            if a == b:
                return 0
            if a > b:
                return 1

        return self.compare_songs(a, b)

    def compare_songs(self, a, b):
        os.system('cls' if os.name == 'nt' else 'clear')

        print("\n\n\n\n")
        print_track_details(a)
        print("")
        print_track_details(b)
        print("\n\n")

        print("Pick Top Track: q  \\  Pick Bottom Track: z  \\  Preview Top Track: [  \\  Preview Bottom Track: ]")

        while True:
            selection = "z"#input("> ")
            if selection == "q":
                return -1
            if selection == "z":
                return 1

            if selection == "[":
                preview_song(self.args, a)
            if selection == "]":
                preview_song(self.args, b)

        return 0

    # Main sorting function
    def sort(self):
        print("Sorting with " + str(self.__dict__))
        if self.n is None:
            self.n = len(self.items)

        # Iterate through subarrays of increasing size
        if self.currSize is None:
            self.currSize = 1
            
        while self.currSize <= self.n - 1:

            # Pick starting points of different
            # subarrays of current size
            self.leftStart = 0
                
            while self.leftStart < self.n - 1:

                # Find endpoints of the subarrays to be merged
                self.mid = min(self.leftStart + self.currSize - 1, self.n - 1)
                self.rightEnd = min(self.leftStart + 2 * self.currSize - 1, self.n - 1)

                # Merge the subarrays arr[leftStart...mid]
                # and arr[mid+1...rightEnd]
                if self.mergeState == None:
                    self.mergeState = MergeSortState.MergeState(self.items, self.leftStart, self.mid, self.rightEnd)
                self.merge(self.items, self.leftStart, self.mid, self.rightEnd)
                self.mergeState = None

                self.leftStart += 2 * self.currSize

                self.save()

            self.currSize = 2 * self.currSize

    def save(self):
        filename = os.path.join(self.args.s, "save-" + str(hash(str(self.__dict__) + str(time.time()))) + ".json")
        print("Saving to " + filename)

        if not os.path.isdir(self.args.s):
            os.mkdir(self.args.s)

        with open(filename, "w") as file:
            file.write(jsonpickle.encode(self))

def get_track_info(track):
    res = {
        "path": track,
        "title": track,
        "artist": "None",
        "album": "None",
        "subalbum": "None",
        "length": "Unknown"
    }

    info = mediainfo(track)

    if "TAG" not in info:
        print(track)
        return res
    tags = info["TAG"]

    if "Title" in tags:
        res["title"] = tags["Title"]
    if "Artist" in tags:
        res["artist"] = tags["Artist"]
    if "Album" in tags:
        res["album"] = tags["Album"]
    if "DiscSubtitle" in tags:
        res["subalbum"] = tags["DiscSubtitle"]

    if "TITLE" in tags:
        res["title"] = tags["TITLE"]
    if "ARTIST" in tags:
        res["artist"] = tags["ARTIST"]
    if "ALBUM" in tags:
        res["album"] = tags["ALBUM"]
    if "DISCSUBTITLE" in tags:
        res["subalbum"] = tags["DISCSUBTITLE"]
        
    if "duration" in info:
        res["length"] = info["duration"]

    return res

def print_track_details(track):
    info = get_track_info(track)

    print(info["title"])
    print("   from " + info["album"] + ("" if info["subalbum"] == "None" else (" -> " + info["subalbum"])))
    print("   by " + info["artist"])
    print("   length: " + info["length"] + "s")

def preview_song(args, song):
    cmd = "mpv \"" + song + "\" --volume=" + args.volume + " --wayland-app-id=song_sorter_mpv"
    os.system(cmd + " > /dev/null")
