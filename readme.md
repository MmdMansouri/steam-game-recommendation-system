# Steam Game Recommendation System

A Steam game recommendation system that combines **Content-Based Recommendation** with **Popularity-Based Recommendation** and Bayesian rating analysis. The system generates candidate games, evaluates and filters them using multiple ranking signals, and produces a final recommendation list based on game similarity and user preferences.

## Overview

The project consists of two main recommendation components:

- **Content-Based Recommendation:** Finds similar games based on descriptive game features and metadata.
- **Popularity-Based Recommendation:** Ranks games using popularity indicators and Bayesian rating scores.

The outputs of these components are passed to a filtering and selection stage, where user preferences such as preferred genres, price range, and supported platforms can also be applied.

## System Architecture

![System Architecture](images/architecture.png)

## Recommendation Workflow

### 1. Content-Based Candidate Generation

The content-based component represents each game using its available metadata and identifies games with similar characteristics.

Depending on the selected features, the recommendation process may use:

- Genres
- Categories
- Tags
- Game descriptions
- Supported languages
- Supported operating systems

The component generates candidate games based on game-to-game similarity.

### 2. Popularity Analysis

The popularity component estimates the overall popularity of games using available dataset features, including:

- Positive and negative review counts
- Number of recommendations
- Estimated owners
- Peak concurrent users (Peak CCU)
- Playtime statistics

These signals are used to calculate popularity scores and rank candidate games.

### 3. Bayesian Rating Score

Bayesian rating provides a more reliable ranking by considering both average ratings and the number of reviews.

This approach reduces the influence of games with very few reviews receiving unusually high average ratings.

### 4. Filtering and Selection

The filtering stage combines candidate games and ranking signals to generate the final recommendations.

User preferences can also be applied during this stage:

- **Preferred Genres:** Filters games based on selected genres.
- **Price Range:** Filters games within the selected budget.
- **Supported Platform:** Considers operating system compatibility.

The selected games are returned as the final recommendation list.

## Dataset

This project uses the **FronkonGames Steam Games Dataset**.

- **Dataset:** [FronkonGames/steam-games-dataset](https://huggingface.co/datasets/FronkonGames/steam-games-dataset)
- **Platform:** Hugging Face

The dataset provides Steam game information and metadata, including:

- Game titles and release information
- Prices
- Genres and categories
- Tags and descriptions
- Supported platforms
- Review and popularity statistics

Refer to the dataset page for the complete schema and available files.

## Project Structure

```text
steam-game-recommendation/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
│   ├── preprocessing/
│   ├── content_based/
│   ├── popularity/
│   ├── filtering/
│   └── recommendation/
├── tests/
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/MmdMansouri/steam-game-recommendation-system
cd steam-game-recommendation
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 5. Download the Dataset

Download the Steam Games Dataset from [Hugging Face](https://huggingface.co/datasets/FronkonGames/steam-games-dataset).

Place the downloaded dataset files in the appropriate data directory.

### 6. Run the Project

Run the project using the appropriate Python entry point after completing the installation and dataset preparation.

## Example Recommendation

The following example shows the final recommendations generated for **The Witcher 3: Wild Hunt**.

**Input Game:** The Witcher 3: Wild Hunt

**Number of Recommendations:** 8

| App ID | Game Title | Price ($) | Genres |
|---:|---|---:|---|
| 1145350 | Hades II | N/A | N/A |
| 20900 | The Witcher: Enhanced Edition Director's Cut | N/A | N/A |
| 2193090 | Witch Rise | N/A | N/A |
| 400910 | Rabi-Ribi | N/A | N/A |
| 973760 | Thronebreaker: The Witcher Tales | 3.99 | Adventure, RPG |
| 1658920 | Crown Wars: The Black Prince | 11.99 | Adventure, RPG, Strategy |
| 446810 | Blossom Tales: The Sleeping King | 3.74 | Action, Adventure |
| 1824120 | Raia Nova | 0.00 | Action, RPG |

output is combine of novelty similarity 
## Project Goals

- Implement content-based game recommendations.
- Develop popularity-based ranking methods.
- Apply Bayesian rating techniques.
- Generate candidate games using similarity measures.
- Combine multiple recommendation signals.
- Incorporate user preferences into the recommendation process.

## Acknowledgements

- [FronkonGames – Steam Games Dataset](https://huggingface.co/datasets/FronkonGames/steam-games-dataset)
