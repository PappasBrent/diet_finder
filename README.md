# Diet Finder

Finds diets that satisfy all one's daily nutrition requirements.

For information on the algorithm behind this code, see this [blog
post](https:///pappasbrent.com/blog/2026/03/17/optimizing-my-diet-with-code.html).

## Dependencies

- `python3`: `sudo apt install python3`

## Quickstart

Run:

```bash
./main.py example_foods.tsv
```

After about a second, the program will print a list of diets to the terminal.
Each diet consists of a list of foods, the number of grams to eat of each food,
the number of calories each food provides, and the total number of grams and
calories of the entire diet. Here is an example of one such diet:

```txt
Diet 1
  Bell pepper             400 grams    80.0 calories
  Carrot                  400 grams    164.0 calories
  Chicken                 200 grams    478.0 calories
  Peanut butter           100 grams    598.0 calories
  Salmon                  200 grams    412.0 calories
  Spinach                 100 grams    23.0 calories
  Tofu                    100 grams    144.0 calories
  Total                   4300 grams    1899.0 calories
```

You can define your own data files to generate more diets with different kinds
of foods. I recommend using [www.foodstruct.com](www.foodstruct.com) to obtain
nutritional data. The data in the sample food file, `example_foods.tsv`, comes
from this site. See [Food Nutrition Data Format
Reference](#food-nutrition-data-format-reference).

You can also configure the maximum number of servings and calories allowed in
found diets. See [Usage Reference](#usage-reference).

## Food Nutrition Data Format Reference

The best way to understand the data format is to read the example food data
file, `example_foods.tsv`. Each data file is a table, where each row represents
a food, and each column represents the food's name, its caloric value, and the
percentage it contributes to your recommended daily intake of various vitamins
and minerals (e.g., 1.0 would represent 1%). The values in each column are
expected to be for *100 grams* of the food they are in the same row of.

Names of columns in their expected order:

```txt
Name
Kcalories
Calcium
Magnesium
Potassium
Zinc
Manganese
Iron
Phosphorous
Sodium
Copper
Selenium
A
D
B1
B3
B6
B12 
E
C
B2
B5
Folate
K
```

## Usage Reference

You can run `./main.py --help` for information on all the different options for
running the diet finder. This information is also presented below.

```txt
usage: main.py [-h] [-c MAX_CALORIES] [-m MAX_DIETS] [-s MAX_TOTAL_SERVINGS]   \
               [-f MAX_SERVINGS_PER_FOOD] filename

positional arguments:
  filename              Name of .tsv file with food nutrition data. This tool
                        will use the data in this file to find diets that
                        satisfy 100% of all one's daily intake of vitamins
                        and minerals.

options:
  -h, --help            show this help message and exit -c MAX_CALORIES,
  --max_calories MAX_CALORIES
                        The maximum number of calories in each diet. Default
                        is 2000
  -m MAX_DIETS, --max_diets MAX_DIETS
                        The maximum number of diets (i.e., combination of
                        different quantities of foods) to find. Default is 5
  -s MAX_TOTAL_SERVINGS, --max_total_servings MAX_TOTAL_SERVINGS
                        The maximum number of total servings across all
                        foods allowed in a diet. Default is {default_}.
  -f MAX_SERVINGS_PER_FOOD, --max_servings_per_food MAX_SERVINGS_PER_FOOD
                        The maximum number of servings for any single food
                        in a diet. Default is {default_}.
```
