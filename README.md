# CineMatch - Movie Recommendation System

## Project Overview
CineMatch is a Python-based movie recommendation system that suggests
similar movies based on the user's selected movie and its genres.

This project was developed as part of the CODSOFT AI Internship.

## Features
- Attractive graphical user interface
- 40 movies in the dataset
- Movie selection using a dropdown menu
- Top 5 similar movie recommendations
- Percentage-based similarity scores
- Clear Results button
- Custom colour scheme and fonts

## Technologies Used
- Python
- Tkinter
- CSV
- Content-Based Recommendation

## Algorithm Used
The system uses Jaccard Similarity to compare movie genres.

Similarity = Common Genres / Total Unique Genres × 100

Movies with higher similarity scores are recommended first.

## Project Structure
- recommendation.py - Main Python program
- movies.csv - Movie dataset
- README.md - Project documentation

## How to Run
1. Download or clone the repository.
2. Make sure Python is installed.
3. Keep all three files in the same folder.
4. Run the following command:

   python recommendation.py

## Requirements
- Python 3
- Tkinter (included with standard Python installations on Windows)

## Internship Details
- Organization: CODSOFT
- Domain: Artificial Intelligence
- Task: 3 - Movie Recommendation System

## Author
Bharathi M 