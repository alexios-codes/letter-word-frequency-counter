#We copy the content of the file into a string, converting the letters to lowercase at the same time.
def read_and_convert(file):
   with open(file,'r',encoding="utf-8") as fout:
      string=fout.read()

#Instead of using lower on the whole text directly:
   new_string=''
   for character in string:
      if character.isalpha(): #There could be a word like I'm, you're etc.
         character=character.lower()
      new_string+=character
   return new_string

#We create the list of only the letters that are in the file (not the whole alphabet).
def create_letter_list(string):
   LIST=[]
   for character in string:
      if character.isalpha():
         if character not in LIST:
            LIST.append(character)
   LIST.sort()
   return LIST

#Substitute for .split() (Conversion from string to list).
def convert_to_list(string):
   LIST=[]
   temp_word=''
   for character in string:
      if character==' ' or character=='\n':
         if temp_word!='':
            LIST.append(temp_word)
            temp_word=''
      else:
         temp_word+=character

   if temp_word!='': #So that the last word is added too, since it has no space or enter on its right.
      LIST.append(temp_word)
   return LIST

#The user enters a file name and we check that the input is valid.
def input_and_check():
   name=input('Enter a .txt file name (UTF-8, English text) to calculate and save frequencies: ')
   while '.txt' not in name:
      print('Wrong input! Give a file ending in .txt! ')
      name=input('Enter a .txt file name (UTF-8, English text) to calculate and save frequencies: ') 
   return name

#Calculation of character frequency (parallel lists).
def char_freq_calc(text_list,alphabet,letter_freq_list):
   for word in text_list:
    for character in word:
        for i in range(len(alphabet)):
            if character==alphabet[i]:
                letter_freq_list[i]+=1

#Saving character frequency to a file.
def char_freq_save(letter_freq_list,letter_list):
   with open('characters.txt','w') as fin:
      for i in range(len(letter_freq_list)):
         fin.write(letter_list[i]+':'+' '+str(letter_freq_list[i])+'\n')#We use the parallel lists again.

#Check if there is/are punctuation mark(s) (one or more) at the end of each word and remove it/them.
def remove_punctuation_mark(text_list):
   for i in range(len(text_list)):
      while not text_list[i][-1].isalpha():
         text_list[i]=text_list[i][:-1]

#Calculation of word frequency (parallel lists).
def word_freq_calc(text_list,unique_words_list,word_freq_list):
   for word in text_list:
      for i in range(len(unique_words_list)):
         if word==unique_words_list[i]:
            word_freq_list[i]+=1

#Saving word frequencies to a file.
def word_freq_save(word_freq_list,unique_words_list):
   with open('words.txt','w') as fin:
      for i in range(len(word_freq_list)):
         fin.write(unique_words_list[i]+':'+' '+str(word_freq_list[i])+'\n')#We use the parallel lists again.

#Bubble sort to show the 10 most frequent letters, frequencies.
def bubble_sort(L1,L2):
   N=len(L1)
   for i in range(N-1):
      for j in range(N-1,i,-1):
         if L1[j]>L1[j-1]:
            L1[j],L1[j-1]=L1[j-1],L1[j]
            L2[j],L2[j-1]=L2[j-1],L2[j]

#Display of the 10 most frequent letters & words.
def top10_letters(letter_list,freq_list):
   print('The 10 most frequent letters: ')
   for i in range(10):
      print(str(i+1)+'.',letter_list[i]+' ('+str(freq_list[i])+')')

def top10_words(unique_words_list,freq_list):
   print('The 10 most frequent words: ')
   for i in range(10):
      print(str(i+1)+'.',unique_words_list[i]+' ('+str(freq_list[i])+')')

#---MAIN---

#Input, conversion, and storage of the content of the original file.
arxeio=input_and_check()
text_string=read_and_convert(arxeio)
TEXT=convert_to_list(text_string)

#Creation of the letter list, setup of letter frequency
LETTERS=create_letter_list(text_string)
CHAR_FREQUENCY=[]
for i in range(len(LETTERS)):
   CHAR_FREQUENCY.append(0)

#Calculation, and saving of character(letter) frequencies to a file.
char_freq_calc(TEXT,LETTERS,CHAR_FREQUENCY)
char_freq_save(CHAR_FREQUENCY,LETTERS)

#Removal of punctuation marks for clean saving of the words.
remove_punctuation_mark(TEXT)

#Alphabetical sorting of the word list.
TEXT.sort()              

#Saving words in a dictionary so that the duplicates are deleted. The goal is to calculate the frequency of the words with parallel lists, same as the calculation of the characters.
WORDS_UNIQUE=list(dict.fromkeys(TEXT))

#Setup of the word frequency list.
WORDS_FREQUENCY=[]
for i in range(len(WORDS_UNIQUE)):
   WORDS_FREQUENCY.append(0)

#Calculation, and saving of word frequencies to a file.
word_freq_calc(TEXT,WORDS_UNIQUE,WORDS_FREQUENCY)
word_freq_save(WORDS_FREQUENCY,WORDS_UNIQUE)

#Sorting of the lists to display the top 10.
bubble_sort(CHAR_FREQUENCY,LETTERS)
bubble_sort(WORDS_FREQUENCY,WORDS_UNIQUE)

#Display of the 10 most frequent letters & words.
top10_letters(LETTERS,CHAR_FREQUENCY)
print()
top10_words(WORDS_UNIQUE,WORDS_FREQUENCY)
