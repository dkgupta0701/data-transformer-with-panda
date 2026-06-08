# Spreadsheet to HTML with Pandas

## Introduction

On input, you have spreadsheet (Excel format) file with multiple sheets.
Each sheet contains the results of a 5 kilometers run.
You should process the input file and generate HTML with "general classification" table as a result.

### Task 1 `Transformer._parse_excel_file`

Read and parse file (path saved in `self.input_path` variable).
Method should return dict where key is a sheet name and value is a Pandas DataFrame object.

### Task 2 `Transformer._process_input`

Process result from Task 1 and output should look like this:
```python
{
    # General rule:
    "First and Last name": {"points": int, "number": int, sheet_name1: int, sheet_name2: int, ...}
    # Example:
    "John Doe": {"points": 289, "number": 3, "No1": 3, "No2": 4, "No3": 7},
    "Georg Martin": {"points": 200, "number": 2, "No1": 1, "No3": 1},
}
```

Please fallow the rules:
* Names are unique, so you don't have to worry about duplicates,
* `number` - The number of runs the runner has participated in,
* `points` - Total number of points gained by runner in all runs he participate, to calculate points for one running event please fallow this rule:
```
1 place: 100 points
2 place: 99 points
3 place: 98 points
...
99 place: 2 points
100 place: 1 point
101 place: 0 points
102 place: 0 points
etc.
...
```
### Task 3 `Transformer._generate_html`

At input, you got a dict from Task 2

Please implement functionality that will return an HTML table as string.
Some `pandas` method is a preferred way to do this.

Table requirements:
* Rename `name` column to `name and surname`,
* Data should be ordered by `points`, `number` and `name and surname` descending where `points` are most important,
* Row number/Index should start from `1`,
* Columns should have fallowing order:
  * `index`
  * `name and surname`
  * `sheet_names` sorted alphabetically
  * `number`
  * `points`
* It should have id `sport-result`,
* It should have class `results` and class `table`,
* Attribute `border=2` should be present,
* None values should be filled with empty string,
* Numbers should be integers only,
* We indent our HTML code 2 spaces.

Example output table looks like [this](example-output-table.html):

![](example-output-table.png)


## Hints

To execute all unit tests, use:

    pip install -e . && pytest
