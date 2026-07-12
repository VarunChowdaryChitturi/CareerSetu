from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)
df = pd.read_csv("cleaned_scholarships.csv")

filter_columns = [
    "State",
    "Gender",
    "Parent Profession",
    "Income",
    "Religion",
    "Community",
    "Disability Status",
    "Scholarship Category"
]

dropdown_options = {}

for col in filter_columns:

    values = (
        df[col]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    values.sort()

    values.insert(0, "NA")

    dropdown_options[col] = values


@app.route("/", methods=["GET", "POST"])
def home():

    filtered_df = df.copy()

    if request.method == "POST":

        for col in filter_columns:

            selected = request.form.get(col)

            if selected and selected != "NA":

                filtered_df = filtered_df[
                    filtered_df[col]
                    .astype(str)
                    .str.contains(
                        selected,
                        case=False,
                        na=False
                    )
                ]

    results = filtered_df.to_dict("records")

    return render_template(
        "index.html",
        filter_columns=filter_columns,
        dropdown_options=dropdown_options,
        results=results
    )


if __name__ == "__main__":
    app.run(debug=True)