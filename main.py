"""Write the one-line pancake recipe."""
import os

LINE = 'Whisk 2c flour:1.5c buttermilk (4:3), 2tbsp sugar, 2tsp baking powder, 1/2tsp soda, 1 egg, 3tbsp brown butter; rest 10min, fry 1/4c medium-low till bubbles pop, flip once; brown butter, toffee depth.'
assert 1 <= len(LINE) <= 200
assert "\n" not in LINE

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
