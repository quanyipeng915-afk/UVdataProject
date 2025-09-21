# UV Data Art Project

A creative coding project that visualizes UV index data through an animated pixel art character on a beach scene. The character's skin tone changes dynamically based on UV exposure levels.

## Project Structure
```
UVdataProject/
├── src/
│   ├── main.py         # Main application entry point
│   ├── character.py    # Character animation and skin tone logic
│   ├── uv_data.py      # UV data fetching and processing
│   └── utils.py        # Utility functions
├── assets/
│   ├── images/         # Place character and background images here
│   └── data/          # UV data files (if needed)
└── requirements.txt    # Project dependencies
```

## Setup Instructions
1. Create a virtual environment:
   ```
   python -m venv venv
   ```

2. Activate the virtual environment:
   - On macOS/Linux:
     ```
     source venv/bin/activate
     ```

3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the Project
```
python src/main.py
```
