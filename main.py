# main.py
from generator import LeetCodeRainWaterGenerator
from emitters import CEmitter, PythonEmitter, JavaEmitter

def main():
    # --- ENTER YOUR CUSTOM LEETCODE INPUT PROBLEMS HERE ---
    # Example 1: [0,1,0,2,1,0,1,3,2,1,2,1] -> Expected output: 6
    # Example 2: [4,2,0,3,2,5]             -> Expected output: 9
    my_leetcode_problem = [4, 2, 0, 3, 2, 5]
    
    print(f"Feeding problem {my_leetcode_problem} to the Compiler Pipeline...")
    generator = LeetCodeRainWaterGenerator()
    
    # Send the test array down into the abstract memory layout builder
    ast_program = generator.generate_problem_solution(my_leetcode_problem)
    
    # Transpile codes cleanly out to text files
    with open("generated_code.py", "w") as py_file:
        py_file.write(PythonEmitter().emit(ast_program))
        
    with open("generated_code.c", "w") as c_file:
        c_file.write(CEmitter().emit(ast_program))
        
    with open("Solution.java", "w") as java_file:
        java_file.write(JavaEmitter().emit(ast_program))
        
    print("Files successfully generated! Testing numerical outputs:\n")

if __name__ == "__main__":
    main()