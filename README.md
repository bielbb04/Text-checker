# 📝 Text Corrector

> Final Programming Project - Universitat de les Illes Balears

A multilingual spell checker developed in Python that allows you to review and correct texts using dictionaries in Catalan, Spanish, and English.

## 👥 Authors

- Biel Barceló Borràs
- Pere Barceló Fuster

**Date:** June 9, 2023

## 🎯 Description

This program performs spell checking on text files using a user-selected dictionary. The system reads the file word by word and offers correction suggestions for words not found in the dictionary, allowing users to decide whether to keep the original word or replace it with one of the suggested corrections.

## ✨ Features

- 🌍 **Multilingual:** Supports dictionaries in Catalan, Spanish, and English
- 🔍 **Intelligent error detection:** Identifies multiple types of spelling errors
- ✏️ **Manual correction:** Option to manually correct words if no suggestions are found
- 📊 **Frequency system:** Uses frequency tables to compare words
- 💾 **Export:** Saves the corrected text to a new file

## 🏗️ Architecture

The project is structured into three main classes:

### 1. `TaulaFrequencies` Class (Frequency Table)

Counts the number of times each letter appears in a word.

**Methods:**
- `actualitzar()`: Adds or increments a letter's counter
- `diferencies()`: Calculates differences between two frequency tables

### 2. `Paraula` Class (Word)

Manages word reading and comparison.

**Methods:**
- `botarBlancs()`: Removes separators between words
- `llegirParaulaFitxer()`: Reads words letter by letter from the file
- `final()`: Checks if the end of the document has been reached
- `__str__()`: Converts the word to a string
- `__eq__()`: Compares two words
- `diferenci1()`: Detects if only one letter differs
- `desordenades()`: Detects if letters are scrambled
- `units()`: Detects combined letter and order changes
- `afegirLletra()`: Detects if there's an extra letter
- `llevarLletra()`: Detects if a letter is missing

### 3. `Diccionari` Class (Dictionary)

Manages the dictionary and searches for alternatives.

**Methods:**
- `existeix()`: Checks if a word exists in the dictionary
- `alternatives()`: Generates a list of potential corrections

## 🚀 How It Works

1. User selects a text file to correct
2. Chooses the dictionary (Catalan, Spanish, or English)
3. Defines the maximum number of correction suggestions
4. For each word not found in the dictionary, the program offers:
   - **Option 0:** Keep the original word
   - **Option -1:** Manually correct
   - **Numbered options:** Select one of the suggestions
5. The corrected text is saved to a new file

## 🔧 Types of Corrections Detected

The program identifies the following types of errors (in order of priority):

1. **One letter difference:** One incorrect letter
2. **Scrambled letters:** Same letters in different order
3. **Combination:** Letter change + scrambling
4. **Extra letter:** One extra letter
5. **Missing letter:** One missing letter

## 📋 Requirements

- Python 3.x
- Dictionary files in txt format (Catalan, Spanish, English)

## 🧪 Testing

The project includes test files to verify the correct operation of each component. Each method has been tested individually, and the complete program has been tested in various scenarios.

## 💡 Conclusions

This project has allowed us to:
- Deeply understand how classes work in Python
- Implement interaction between multiple classes
- Solve larger-scale programming problems
- Work collaboratively as a team

## 🤝 Work Methodology

Development was carried out collaboratively, with both authors actively participating in both programming and documentation, through in-person sessions and communication via Discord.

## 📄 License

Academic project - Universitat de les Illes Balears

---

**Escola Politècnica Superior**
