#!/usr/bin/env python3

import argparse
import functools
import pathlib

names = []
kcalories = []
nutrition_table = []

max_calories: int
max_diets: int
max_servings_per_food: int


def get_diet_calories(diet: list[int]) -> int:
    kcal = 0
    for i, count in enumerate(diet):
        kcal += kcalories[i] * count
    return kcal


def is_solved(diet: list[int]) -> bool:
    nutrition = [0 for _ in range(len(nutrition_table[0]))]
    for i, count in enumerate(diet):
        if count > 0:
            for j, nutrient_value in enumerate(nutrition_table[i]):
                nutrition[j] += nutrient_value * count
    return all([nutrient_value >= 100 for nutrient_value in nutrition])


# TODO(Brent): Refactor this function to use a BFS approach instead. That
# should return more varied diets. Will want to use a dictionary to cache
# previous results instead of @cache. Can also experiment with heuristics for
# finding diets faster.
@functools.cache
def solve(diet: tuple[int], n: int) -> set[tuple[int]]:
    if get_diet_calories(diet) > max_calories:
        return set()
    if is_solved(diet):
        return set([diet])
    if n == 0:
        return set()

    diets = set()
    for i in range(len(nutrition_table)):
        if diet[i] >= max_servings_per_food:
            continue
        new_diet = list(diet)
        new_diet[i] += 1
        for resulting_diet in solve(tuple(new_diet), n-1):
            diets.add(resulting_diet)
            if len(diets) >= max_diets:
                return diets

    return diets

class Arguments(argparse.Namespace):
    filename: pathlib.Path
    max_calories: int
    max_diets: int
    max_total_servings: int
    max_servings_per_food: int


def parse_arguments() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("filename", type=pathlib.Path,
                        help="Name of .tsv file with food nutrition data. This tool will use the data in this file to find diets that satisfy 100%% of all one's daily intake of vitamins and minerals.")
    default_=2000
    parser.add_argument("-c", "--max_calories", type=int, default=default_,
                        help=f"The maximum number of calories in each diet. Default is {default_}")
    default_=5
    parser.add_argument("-m", "--max_diets", type=int, default=default_,
                        help=f"The maximum number of diets (i.e., combination of different quantities of foods) to find. Default is {default_}")
    default_=15
    parser.add_argument("-s", "--max_total_servings", type=int, default=default_,
                        help="The maximum number of total servings across all foods allowed in a diet. Default is {default_}.")
    default_=4
    parser.add_argument("-f", "--max_servings_per_food", type=int, default=default_,
                        help="The maximum number of servings for any single food in a diet. Default is {default_}.")
    arguments = Arguments()
    parser.parse_args(namespace=arguments)
    return arguments

def main() -> int:
    global max_calories
    global max_diets
    global max_servings_per_food

    arguments = parse_arguments()
    max_calories = arguments.max_calories
    max_diets = arguments.max_diets
    max_servings_per_food = arguments.max_servings_per_food
    
    with open(arguments.filename) as fp:
        for line in fp.readlines()[1:]:
            name, kcal, *nutrition = line.split('\t')
            del nutrition[7] # Remove sodium since most people eat too much of it anyway...
            names.append(name)
            kcalories.append(float(kcal))
            nutrition = [float(n) for n in nutrition]
            nutrition_table.append(nutrition)

    diet = tuple(0 for _ in names)
    diets = list(solve(diet, arguments.max_total_servings))
    diets.sort(key=get_diet_calories, reverse=True)

    if len(diets) == 0:
        print("No diets :(")
    else:
        for i, diet in enumerate(diets, 1):
            print("Diet", i)
            total_g = 0
            total_kcal = 0
            for j, count in enumerate(diet):
                if count > 0:
                    g = count * 100
                    kcal = kcalories[j] * count
                    print(f'  {names[j]:<24}{g} {"grams":<8} {kcal} calories')
                    total_g += g * count
                    total_kcal += kcal
            print(f'  {"Total":<24}{total_g} {"grams":<8} {total_kcal} calories')

    return 0

if __name__ == '__main__':
    exit(main())
