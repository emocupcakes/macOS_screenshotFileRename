# last updated on 2025-10-09

import os, sys, shutil
from datetime import datetime

path = r'./'
source_directory = r"./source_screenshots"  
destination_directory = r"./output_screenshots"

myFiles = os.listdir(source_directory)
myFiles.sort()

count = 0

def is_valid_date(date_string, date_format):
    try:
        datetime.strptime(date_string, date_format)
        return True
    except:
        return False

def subrout(arr, atIdx, origFilename, abortedFilesList):
    
    timeArr = arr[atIdx+1].split('.')
    date_string = str(arr[atIdx-1])

    if (is_valid_date(date_string, "%Y-%m-%d") == False or not arr[0].lower().startswith("screen")):
        #invalid date, or looks like bad filename/not screenshot
        badFilename = ' '.join(arr)
        # print("\n", "Abort rename, Ran into issue with: ", badFilename)
        # sys.exit(1)
        abortedFilesList.append(badFilename)
        return
    
    global count;
    count += 1

    os.makedirs(destination_directory, exist_ok=True)
    hourInt = int(timeArr[0])

    if arr[atIdx+2].startswith('AM'):

        if hourInt == 12:
            hourInt = hourInt - 12

        if hourInt < 10:
            timeArr[0] = '0' + str(hourInt)
        else:
            timeArr[0] = str(hourInt)

        tString = '.'.join(timeArr)

    else:   
        # PM
        if hourInt == 12:
            # dont do anything
            pass
        elif hourInt < 12:
            hourInt = hourInt + 12
            timeArr[0] = str(hourInt)

    time_string = '.'.join(timeArr)
    
    tail_string = arr[atIdx+2:][-1]

    if tail_string.split('.')[0].lower() == 'am' or tail_string.split('.')[0].lower() == 'pm':
        tail_string = tail_string.split('.')[-1]

    new_filename = 'Screenshot' + ' ' + date_string + ' ' + time_string + '.' + tail_string

    try:
        print(origFilename + '\t' + '-->' + '\t' + new_filename)
        
        source_path = os.path.join(source_directory, origFilename)
        destination_path = os.path.join(destination_directory, new_filename)

        shutil.copy(source_path, destination_path)

    except Exception as ex:
        print(f"An error occurred: {ex}")

    # os.rename(os.path.join(path, filename), os.path.join(path, newName))

def main():

    myFiles = os.listdir(source_directory)
    myFiles.sort()

    skippedFilesList = []
    abortedFilesList = []

    for filename in myFiles:
        arr = filename.split()

        if arr[-1].endswith('.py'):
            continue

        # print(arr)
        # print(len(arr), arr)

        if 'at' in arr and arr[-1].endswith('.png'):
            atIdx = arr.index('at')
            # print("at found at index: ", atIdx)
            subrout(arr, atIdx, filename, abortedFilesList)

        else:
            # print("at not found in string")
            skippedFilesList.append(filename)
            
    print("Rename Completed Count:", count, '\n')

    if len(abortedFilesList) > 0:
        print("Aborted Files Count: ", len(abortedFilesList))
        # print("Aborted Files:")
        print("\n".join(abortedFilesList))
        print()

    print("Skipped Files Count:", len(skippedFilesList))
    # print("Skipped Files:")
    print('\n'.join(skippedFilesList))

    for skippedFilename in skippedFilesList:
        try:                    
            source_path = os.path.join(source_directory, skippedFilename)
            destination_path = os.path.join(destination_directory, skippedFilename)

            shutil.copy(source_path, destination_path)

        except Exception as ex:
            print(f"An error occurred: {ex}")


if __name__ == "__main__":
    main()
