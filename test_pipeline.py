# test_pipeline.py
import unittest
from environment import Environment
from nodes import Type
from generator import RandomProgramGenerator
from emitters import CEmitter, PythonEmitter, JavaEmitter

class TestCompilerPipeline(unittest.TestCase):
    
    def test_environment_scoping(self):
        """Verifies that variable scoping and type lookup work correctly."""
        env = Environment()
        env.define("x", Type.INT)
        
        self.assertEqual(env.lookup("x"), Type.INT)
        self.assertIn("x", env.get_all_by_type(Type.INT))
        
        # Test nested scope isolation
        env.enter_scope()
        env.define("y", Type.BOOL)
        self.assertEqual(env.lookup("y"), Type.BOOL)
        env.exit_scope()
        
        # 'y' should no longer exist after exiting scope
        self.assertIsNone(env.lookup("y"))

    def test_stress_generation(self):
        """Generates 100 random programs to ensure no edge-case crashes occur."""
        c_emitter = CEmitter()
        py_emitter = PythonEmitter()
        java_emitter = JavaEmitter()
        
        for i in range(100):
            try:
                gen = RandomProgramGenerator(max_depth=3)
                ast = gen.generate_program(num_statements=10)
                
                # Ensure all emitters can process the resulting AST
                c_code = c_emitter.emit(ast)
                py_code = py_emitter.emit(ast)
                java_code = java_emitter.emit(ast)
                
                self.assertTrue(len(c_code) > 0)
                self.assertTrue(len(py_code) > 0)
                self.assertTrue(len(java_code) > 0)
            except Exception as e:
                self.fail(f"Pipeline crashed on iteration {i} with error: {e}")

if __name__ == "__main__":
    unittest.main()