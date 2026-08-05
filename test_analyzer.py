
from problem_analyzer import analyze_problem


problem = """
Customer delivery time has increased
and complaints are rising.
"""


result = analyze_problem(problem)


for key,value in result.items():

    print(key,":",value)