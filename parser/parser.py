from plan.query_plan import QueryPlan

class SQLParser:
    def parse(self, query: str) -> QueryPlan:
        tokens = query.strip().split()
        command = tokens[0].upper()

        if command in ('EXIT', 'QUIT', '\\Q'):
            command = 'EXIT'
            return QueryPlan(statement_type=command, raw=query)

        if command in ('CLEAR', 'CLS', '\\C'):
            command = 'CLEAR'
            return QueryPlan(statement_type=command, raw=query)

        if command == 'CREATE' and tokens[1].upper() == 'TABLE':
            table_name = tokens[2]
            columns_part = query[query.find("(")+1:query.find(")")]
            columns = [col.strip().split() for col in columns_part.split(",")]
            return QueryPlan(
                statement_type='CREATE_TABLE',
                raw=query,
                table_name=table_name,
                columns=columns
            )

        return QueryPlan(statement_type=command, raw=query)