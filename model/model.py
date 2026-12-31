from database.dao import Dao
import networkx as nx
from database.dao import Dao

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._users_list = []
        self._id.map = {}
        self.load_all_users()

    def load_all_users(self):
        self._users_list = Dao.read_all_users()
        for u in self._users_list:
            self._id_map[u.user_id] = u  # collego ogni id al suo User


    def build_graph(self, n_bus):
        self._graph.clear()

        for user_id in Dao.get_users(n_bus):
            self._graph.add_node(self._id_map[user_id])

        for id1, id2, peso in Dao.get_business_comune():
            u1 = self._id_map[id1]
            u2 = self._id_map[id2]
            if u1 in self._graph and u2 in self._graph:  # solo se entrambi sono nodi
                self._graph.add_edge(u1, u2, weight=peso)

    def get_num_nodi(self):
        return self._graph.number_of_nodes()

    def get_num_archi(self):
        return self._graph.number_of_edges()

    def get_utenti_connessi(self):
        result = []
        for u in self._graph.nodes:
            strength = self._graph.degree(u, weight="weight")  # somma dei pesi degli archi di u
            result.append((u, strength))
        result.sort(key=lambda x: x[1], reverse=True)  # ordine decrescente di strength
        return result

