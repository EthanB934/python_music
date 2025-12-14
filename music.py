import random
import math

note_list = [
    "A",
    "A#/Bb",
    "B",
    "C",
    "C#/Db",
    "D",
    "D#/Eb",
    "E",
    "F",
    "F#/Gb",
    "G",
    "G#/Ab",
    ]


even_intervals = {
    0: "Root Note",
    2: "Major Second",
    4: "Major Third",
    6: "Augmented Fourth",
    8: "Minor Sixth",
    10: "Minor Seventh",
}

odd_intervals = {
    1: "Minor Second",
    3: "Minor Third",
    5: "Perfect Fourth",
    7: "Perfect Fifth",
    9: "Major Sixth",
    11: "Major Seventh"
}

def randomNote(number_of_notes_to_generate: int, previous_generation_of_notes: list, sort: bool):
    # Set recursive limit
    iterations = number_of_notes_to_generate

    # Persists returns from previous recursion
    generated_notes_list = previous_generation_of_notes

    # Iteration is complete, return
    if iterations == 0:
        # Sort the generated list?
        if sort:
            # Yes, sort it
            return sorted(generated_notes_list)
        else:
            # No, keep the original placement
            return generated_notes_list
    
    
    # Calculate random integer 
    randomIndex = math.floor(
        random.randint(0, len(note_list) - 1)
        )

    # Is current index value included in generated list?
    if note_list[randomIndex] in generated_notes_list:
        # Yes, reroll value
        return randomNote(iterations, generated_notes_list, sort)
    else:
        # No, append new value in generated list
        generated_notes_list.append(note_list[randomIndex])
        # Decrement recursive counter
        iterations -= 1
        # Recur
        return randomNote(iterations, generated_notes_list, sort)

my_notes = randomNote(7, [], False)


def reorganize_note_list_by_root_note(root_note):
    new_list_starting_with_root = []

    current_index_of_root_note = note_list.index(root_note)

    index = current_index_of_root_note

    for note in note_list:
        if index == len(note_list):
            index = 0
        new_list_starting_with_root.append(note_list[index])
        index += 1

    return new_list_starting_with_root

def findNoteIntervals(generated_notes_list):
    firstElementIndex = 0
    root_note = generated_notes_list[firstElementIndex]
    interval_dictionary_for_provided_notes = {}

    note_list_root_note_index = 0

    list_beginning_with_root = reorganize_note_list_by_root_note(root_note)

    for note in generated_notes_list:
            if note == root_note:
                 note_list_root_note_index += list_beginning_with_root.index(note)

            elementIndex = list_beginning_with_root.index(note)

            intervalDistance  = abs(note_list_root_note_index - elementIndex)
            
            if intervalDistance in even_intervals:
                 interval_dictionary_for_provided_notes[note] = even_intervals[intervalDistance]
            if intervalDistance in odd_intervals:
                 interval_dictionary_for_provided_notes[note] = odd_intervals[intervalDistance]

    return interval_dictionary_for_provided_notes
            
note_relationships = findNoteIntervals(my_notes)

for note, relation in note_relationships.items():
     print(note, relation)
