import xml.etree.ElementTree as ET
import xmlschema

def get_xml():
    tree = ET.parse("test.xml")
    root = tree.getroot()
    return root


def schema_validation(tree):
    schema = xmlschema.XMLSchema("schema.xsd")
    if schema.is_valid(tree):
        print("✅ The XML document is valid.")
    else:
        print("❌ The XML document is invalid.")
        # Optionally print errors
        for error in schema.iter_errors(tree):
            print(f"Error: {error}")
    
root = get_xml()
schema_validation(root)