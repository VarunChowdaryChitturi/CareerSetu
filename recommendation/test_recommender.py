from recommendation.recommender import get_recommendations

example_profile = {
    "class": 10,
    "interests": [{"name": "programming"}, {"name": "problem solving"}],
    "subjects": [{"name": "maths"}],
    "aspirations": [{"name": "become an engineer"}]
}

def test():
    results = get_recommendations(example_profile, top_n=5)
    for r in results:
        print(r)

if __name__ == "__main__":
    test()