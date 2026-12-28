from langchain_community.document_loaders import TextLoader

def load_text_file():
    loader = TextLoader('sample_data/global_earth_environment.txt')
    return loader.load()

print(load_text_file())