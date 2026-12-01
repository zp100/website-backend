# To generate 2of12inf.txt:
#   Go to https://wordlist.aspell.net/12dicts/.
#   Download the zipped folder and extract it.
#   Open the "American" folder and open "2of12inf.txt", select all, and copy-paste into file.
#   Delete all words that contain non-lowercase-letters.
#   Delete all single-letter words.
#   Delete all end-of-line special symbols.
# To generate 3of6game.txt:
#   Same except from the "International" folder.
# To generate esdb60.txt:
#   Go to https://app.aspell.net/create.
#   Uncheck "Roman Numerals".
#   Click "Download as Word List".
#   Scroll down to the start of lowercase words, select to the end of the page, and copy-paste into file.
#   Delete all words that contain non-lowercase-letters.
#   Delete all single-letter words.
# To generate esdb50.txt:
#   Same except change "?max_size=60" to "?max_size=50" in the word list page's URL.
# To generate esdb40.txt:
#   Same except change "?max_size=60" to "?max_size=40" in the word list page's URL.
# To compare changes:
#   git diff HEAD src/routes/pangrams/word_list.txt | grep '^[+-][^+-]' > diff.txt

folder = 'src/routes/pangrams/'

def get(file_name, max_len=999):
    with open(f"{folder}/{file_name}") as file:
        return { word.strip() for word in file.readlines() if len(word.strip()) <= max_len }

small_words = get('esdb50.txt', max_len=5)
common_words = get('esdb40.txt')
dictionary_words = get('2of12inf.txt')

all_words = small_words.union(common_words).intersection(dictionary_words)
all_words.remove('dost')
all_words.remove('doth')
all_words.remove('hast')
all_words.remove('hath')
all_words.remove('shalt')
all_words.add('pangram')
all_words.add('pangrams')

word_list = list(all_words)
word_list.sort()

with open(f"{folder}/word_list.txt", 'w') as file:
    file.writelines([ f"{word}\n" for word in word_list ])
