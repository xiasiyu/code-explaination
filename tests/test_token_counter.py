from src.schema import Message
from src.utils.token_counter import count_message_tokens
from src.utils.token_counter import messages_to_list_dict


def test_to_list_dict():
    messages = [
        Message(role="system", content="hello"),
        Message(role="user", content="world"),
    ]

    message_list = messages_to_list_dict(messages)
    assert message_list == [
        {"role": "system", "name": "", "content": "hello"},
        {"role": "user", "name": "", "content": "world"},
    ]


def test_count_message_tokens():
    example_messages = [
        {
            "role": "system",
            "content": "You are a helpful, pattern-following assistant that translates corporate jargon into plain English.",
        },
        {
            "role": "system",
            "name": "example_user",
            "content": "New synergies will help drive top-line growth.",
        },
        {
            "role": "system",
            "name": "example_assistant",
            "content": "Things working well together will increase revenue.",
        },
        {
            "role": "system",
            "name": "example_user",
            "content": "Let's circle back when we have more bandwidth to touch base on opportunities for increased leverage.",
        },
        {
            "role": "system",
            "name": "example_assistant",
            "content": "Let's talk later when we're less busy about how to do better.",
        },
        {
            "role": "user",
            "content": "This late pivot means we don't have time to boil the ocean for the client deliverable.",
        },
    ]
    # 129 tokens for default model (gpt-3.5-turbo-0613)
    assert count_message_tokens(example_messages) == 129

    # 129 tokens for gpt4-0613
    assert count_message_tokens(example_messages, model="gpt-4-0613") == 129
