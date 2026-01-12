'''
Imagine you're developing a program for a music streaming service. You want to recommend songs to users based on their favorite artists. Dictionaries can efficiently store artist names as keys and their popular songs as values.

Here is a brief overview of the steps you will complete in this lesson: 

Define the Dictionary
Add Key/Value Pairs 
Accessing Data
Iterating Through Songs
Conditional Recommendation (Decision Point)
'''
#Define the Dictionary
artist_song = {
    "The Beatles": ["Hey Jude", "Let It Be", "Yesterday"],
    "Taylor Swift": ["Shake It Off", "Love Story", "Blank Space"],
    "Ed Sheeran": ["Perfect", "Thinking Out Loud", "Photograph"]
}

def get_user_input():
    artist = input("Enter your favourite artist : ").title()
    return artist

def main():
    artist = get_user_input()
    if artist in artist_song:
        print(f"Hey it is nice that you're here, we recommend ${artist_song[artist]} by ${artist}")
        for songs in artist_song[artist]:
            print(songs)
            
    else:
        print("There was no match for the artist: $ {artist}, try")
        
        for artist in artist_song:
            print(f"songs by: {artist}")
            
            for song in artist_song[artist]:
                print(song)
                
main()                        
