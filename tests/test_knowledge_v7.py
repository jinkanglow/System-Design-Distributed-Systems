import json,pathlib,unittest
R=pathlib.Path(__file__).resolve().parents[1]
class KnowledgeV7(unittest.TestCase):
 def test_layers_and_links(self):
  c=json.loads((R/'knowledge/mechanisms/mechanism-cards-v7.json').read_text()); ids={x['id'] for x in c};self.assertEqual(len(c),72)
  for x in c:
   self.assertEqual(len(x['eight_layers']),8)
   self.assertTrue(all(x['eight_layers'].values()))
   self.assertTrue(all(y['id'] in ids for y in x['dependencies']))
 def test_provenance(self):
  c=json.loads((R/'knowledge/mechanisms/mechanism-cards-v7.json').read_text());self.assertTrue(all(x['execution_status']=='NOT_RUN' for x in c))
