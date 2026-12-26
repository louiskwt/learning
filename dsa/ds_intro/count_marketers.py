def count_marketers(job_titles: list[str]) -> int:
    counter = 0
    for title in job_titles:
        if 'marketer' in title.lower():
            counter += 1
    return counter