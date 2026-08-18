from llama_index.core import VectorStoreIndex


class IndexBuilder:

    def build(self, nodes):

        for i, node in enumerate(nodes):

            print(f"Testing node {i+1}/{len(nodes)}")

            try:
                VectorStoreIndex([node])
            except Exception as e:
                print(f"FAILED on node {i}")
                print(e)
                print(node)
                raise

        print("All nodes are valid!")

        return VectorStoreIndex(nodes)