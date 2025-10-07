from few_shot import FewShotPosts

few_shot = FewShotPosts()
def get_length_str(length):
    if length == "Short":
        return "1 to 5 lines"
    if length == "Medium":
        return "6 to 10 lines"
    if length == "Long":
        return "11 to 15 lines"


def generate_post(length, language, tag,custom_text,llm):
    topic=custom_text.strip() if custom_text.strip() else tag
    prompt = get_prompt(length, language, tag,custom_text)
    response = llm.invoke(prompt)
    return response.content


def get_prompt(length, language, tag,custom_text):
    length_str = get_length_str(length)

    prompt = f'''
    Generate a LinkedIn post using the below information. No preamble.

    1) Topic: {tag}
    2) Length: {length_str}
    3) Language: {language}
    '''
    if custom_text.strip():
        prompt+=f"4)custom topic:{custom_text}\n"
        prompt+="if custom topic is provided , creae post according to this instead of using the tag reference.\n"
    else:
        prompt+="4)custom topic:None\n"
    prompt += '''
    If Language is Hinglish then it means it is a mix of Hindi and English.
    If Language is Telugu then it means generate it in Telugu language. 
    The script for the generated post should always be English.
    And also use LinkedIn trending emojis for post.
'''


    examples = few_shot.get_filtered_posts(length, language, tag)

    if len(examples) > 0:
        prompt += "4) Use the writing style as per the following examples."

    for i, post in enumerate(examples):
        post_text = post['text']
        prompt += f'\n\n Example {i+1}: \n\n {post_text}'

        if i == 1: # Use max two samples
            break

    return prompt


if __name__ == "__main__":
    print(generate_post("Medium", "English", "Mental Health"))