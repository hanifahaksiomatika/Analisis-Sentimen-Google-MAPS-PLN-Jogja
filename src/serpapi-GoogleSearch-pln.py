from serpapi import GoogleSearch
from urllib.parse import urlsplit, parse_qsl
import json
import pandas as pd

params = {
    "engine": "google_maps_reviews",
    "hl": "id",
    "api_key": "API KEY",
    "data_id": "0x2e7a5741facf3c61:0xb53a11003f47f8d1"
}

search = GoogleSearch(params)


reviews = []

page_num = 0
while True:
    page_num += 1
    results = search.get_dict()
    if "error" in results:
        print(f"Error dari API: {results['error']}")
        break
    print(f"Extracting reviews from {page_num} page.")

    if not "error" in results:
        for result in results.get("reviews", []): 
            reviews.append({
                "page": page_num,
                "name": result.get("user").get("name"),
                "rating": result.get("rating"),
                "date": result.get("date"),
                "snippet": result.get("snippet"),
                "local_guide": result.get("user").get("local_guide"),
                # other data
            })
    else:
        print(results["error"])
        break
    pagination = results.get("serpapi_pagination", {})

    if pagination and pagination.get("next") and pagination.get("next_page_token"):
        search.params_dict.update(dict(parse_qsl(urlsplit(pagination["next"]).query)))
    else:
        break
    if results.get("serpapi_pagination").get("next") and results.get("serpapi_pagination").get("next_page_token"):
        # split URL in parts as a dict and update search "params" variable to a new page that will be passed to GoogleSearch()
        search.params_dict.update(dict(parse_qsl(urlsplit(results["serpapi_pagination"]["next"]).query)))
        #search.params_dict.update(dict(parse_qsl(urlsplit(results["serpapi_pagination"]["next"]).query)))
        #print(result)
    else:
        break


print(json.dumps(reviews, indent=2, ensure_ascii=False))
df = pd.DataFrame(reviews)
df.to_csv(f"data.csv", index=False)