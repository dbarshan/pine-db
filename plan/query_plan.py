import json


class QueryPlan:
    def __init__(self, statement_type: str, raw: str, table_name: str = None, columns: list = None):
        self.statement_type = statement_type
        self.raw_query = raw
        self.table_name = table_name
        self.columns = columns

    def __str__(self):
        return json.dumps(self.__dict__, indent=2)