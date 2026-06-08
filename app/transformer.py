import io
import typing

import pandas as pd

ResultsType = typing.Dict[str, typing.Dict]
HTML = "html"


class Transformer:
    def __init__(self, input_path: str, output_path: str = "result.html") -> None:
        self.input_path = input_path
        self.output_path = output_path

    def generate(self, output_type: str) -> None:
        results = self._process_input()
        output = ""
        if output_type == HTML:
            output = self._generate_html(results)
        self._save_output_file(output)

    def _parse_excel_file(self) -> typing.Dict[str, pd.DataFrame]:
        """TODO Task #1"""
        #read excel file and return a dict of dataframes, where the key is the sheet name and the value is the dataframe
        data = pd.read_excel(self.input_path, sheet_name=None)
        return data

    def _process_input(self) -> ResultsType:
        results: ResultsType = {}
        parsed_excel = self._parse_excel_file()
        # TODO: Task #2
        
        aggregated: typing.Dict[str, typing.Dict[str, int]] = {}

        for sheet_name, df in parsed_excel.items():
            name_col = next(
                (c for c in df.columns if str(c).strip().lower() == "name"),
                None,
            )
            place_col = next(
                (c for c in df.columns if str(c).strip().lower() == "place"),
                None,
            )

            if name_col is None or place_col is None:
                continue

            for _, row in df.iterrows():
                raw_name = row[name_col]
                if pd.isna(raw_name):
                    continue

                name = str(raw_name).strip()
                if not name:
                    continue

                place = None
                if not pd.isna(row[place_col]):
                    try:
                        place = int(row[place_col])
                    except (TypeError, ValueError):
                        place = None

                if place is None:
                    continue

                entry = aggregated.setdefault(
                    name,
                    {"points": 0, "number": 0},
                )
                entry["number"] += 1

                # Calculate points based on place: points = 101 - place
                points = max(0, 101 - place)
                entry["points"] += points

                # Store the place value for this competition sheet
                entry[sheet_name] = place

        return aggregated

    def _generate_html(self, results: ResultsType) -> str:
        """TODO Task #3"""
        # results is a flat dictionary where keys are names and values are their data
        all_people = results
        all_no_columns = set()
        
        # Track all No columns that exist
        for name, data in all_people.items():
            for key in data.keys():
                if key.startswith("No"):
                    all_no_columns.add(key)

        # Sort the No columns
        sorted_no_columns = sorted(all_no_columns)

        # Sort people by points descending, then number descending
        # For ties, maintain insertion order (stable sort)
        sorted_people = sorted(
            all_people.items(),
            key=lambda x: (-x[1].get("points", 0), -x[1].get("number", 0))
        )

        # Build HTML manually to match expected format exactly
        html_lines = []
        html_lines.append('<table border="2" class="dataframe results table" id="sport-result">')
        html_lines.append('  <thead>')
        html_lines.append('    <tr style="text-align: right;">')
        html_lines.append('      <th></th>')
        html_lines.append('      <th>name and surname</th>')
        
        for no_col in sorted_no_columns:
            html_lines.append(f'      <th>{no_col}</th>')
        
        html_lines.append('      <th>number</th>')
        html_lines.append('      <th>points</th>')
        html_lines.append('    </tr>')
        html_lines.append('  </thead>')
        html_lines.append('  <tbody>')

        for idx, (name, data) in enumerate(sorted_people, 1):
            html_lines.append('    <tr>')
            html_lines.append(f'      <th>{idx}</th>')
            html_lines.append(f'      <td>{name}</td>')
            
            for no_col in sorted_no_columns:
                value = data.get(no_col, "")
                html_lines.append(f'      <td>{value}</td>')
            
            html_lines.append(f'      <td>{data.get("number", 0)}</td>')
            html_lines.append(f'      <td>{data.get("points", 0)}</td>')
            html_lines.append('    </tr>')

        html_lines.append('  </tbody>')
        html_lines.append('</table>')

        return '\n'.join(html_lines)

    def _save_output_file(self, value: str) -> None:
        with open(self.output_path, "w") as f:
            f.write(value)
