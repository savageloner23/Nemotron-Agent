import ast


class PythonChecker:

    def check(self, filename):

        try:

            with open(
                filename,
                "r",
                encoding="utf-8"
            ) as f:

                source = f.read()

            ast.parse(source)

            return {
                "success": True,
                "message": "Syntax OK"
            }

        except Exception as e:

            return {
                "success": False,
                "message": str(e)
            }