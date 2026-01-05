import re
from typing import Any, List
from ..core.plugin_loader import Plugin

class CalculatorPlugin(Plugin):
    name = "Calculator Plugin"
    version = "1.0.0"
    description = "Perform mathematical calculations"
    author = "SafwaanBuddy Team"
    
    def execute(self, expression: str, *args, **kwargs) -> Any:
        try:
            safe_expr = self._sanitize_expression(expression)
            result = eval(safe_expr, {"__builtins__": {}}, {})
            return f"Result: {result}"
        except Exception as e:
            return f"Error calculating: {str(e)}"
    
    def _sanitize_expression(self, expr: str) -> str:
        expr = expr.replace('^', '**')
        expr = re.sub(r'[^0-9+\-*/().%\s]', '', expr)
        return expr
    
    def get_commands(self) -> List[str]:
        return ['calculate', 'compute', 'math']
