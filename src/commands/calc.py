import numexpr 

def calc_mode():
    calc = input("calc: ")
    expr = numexpr.evaluate(calc)
    print(f"Result: {expr}")
