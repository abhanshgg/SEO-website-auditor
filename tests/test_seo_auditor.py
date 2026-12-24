from seo_auditor import audit_html, calculate_score


def _make_html(
    title="A Well Structured Example SEO Page Title",
    description="This is a carefully written meta description that easily meets the recommended length between seventy and one hundred sixty characters.",
    h1="<h1>Main Heading</h1>",
    img='<img src="hero.png" alt="Hero banner">',
    canonical='<link rel="canonical" href="https://example.com/">',
    robots="",
    viewport='<meta name="viewport" content="width=device-width, initial-scale=1.0">',
    word_count=320,
):
    body_words = " ".join(["keyword"] * word_count)
    return f"""<!DOCTYPE html>
<html>
<head>
  <title>{title}</title>
  <meta name="description" content="{description}">
  {canonical}
  {robots}
  {viewport}
</head>
<body>
  {h1}
  {img}
  <p>{body_words}</p>
</body>
</html>"""


def test_audit_html_all_passing():
    html = _make_html()
    results = audit_html(html, "https://example.com/", load_time=0.45, https_ok=True)
    assert len(results) == 10
    assert all(item["passed"] for item in results)
    assert calculate_score(results) == 100


def test_audit_html_detects_noindex_and_missing_tags():
    html = _make_html(
        title="Short",
        description="",
        h1="",
        img='<img src="no-alt.png">',
        canonical="",
        robots='<meta name="robots" content="noindex, nofollow">',
        viewport="",
        word_count=20,
    )
    results = audit_html(html, "http://example.com/", load_time=3.5, https_ok=False)
    by_name = {r["name"]: r for r in results}

    assert not by_name["Title tag"]["passed"]
    assert not by_name["Meta description"]["passed"]
    assert not by_name["H1 heading"]["passed"]
    assert not by_name["Image alt text"]["passed"]
    assert not by_name["Canonical tag"]["passed"]
    assert not by_name["Indexable (no 'noindex')"]["passed"]
    assert not by_name["Mobile viewport"]["passed"]
    assert not by_name["HTTPS"]["passed"]
    assert not by_name["Load time"]["passed"]
    assert not by_name["Content length"]["passed"]
    assert calculate_score(results) == 0
