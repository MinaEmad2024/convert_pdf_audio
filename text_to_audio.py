import elevenlabs
from elevenlabs.client import ElevenLabs


from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer

txt = [ ]
page = extract_pages(pdf_file="economist.pdf", page_numbers=[101],)  #extract exact page from a pdf document 
for page_layout in page:
    for element in page_layout:
        if isinstance(element, LTTextContainer):
            txt.append(element.get_text())
# print(len(txt))      # no. of paragraphs
# print(txt) # list of elements

text_to_convert = txt[2] # certain elements
print(txt[2])  # certain element


########### convert text to audio using text labs ################
client = ElevenLabs(
    api_key="sk_29aae72c8dc13943682bcb59fa0f9930d6152896e0855e84",
)

audio = client.text_to_speech.convert(
    text = text_to_convert,
    voice_id="JBFqnCBsd6RMkjVDRZzb",
)

elevenlabs.play(audio, use_ffmpeg=False)  ## make ffmeg use = True will require more modifications according to the link
                                          #https://github.com/elevenlabs/elevenlabs-python/issues/56