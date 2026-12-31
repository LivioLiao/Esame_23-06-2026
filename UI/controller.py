from model.model import Model
from UI.view import View
import flet as ft

class Controller:
    def __init__(self, view : View, model : Model):
        self._view = view
        self._model = model

    def handler_crea_grafo(self, e):
        try:
            n_bus = int(self._view._txt_nBus.value)  # il testo deve essere un intero
        except (ValueError, TypeError):
            self._view.show_alert("Inserire un numero intero")
            return
        if n_bus <= 0:  # la traccia chiede maggiore di 0
            self._view.show_alert("Il numero deve essere maggiore di 0")
            return

        self._model.build_graph(n_bus)

        self._view._lst_result.controls.clear()  # pulisco i risultati vecchi
        self._view._lst_result.controls.append(ft.Text(f"Numero di nodi: {self._model.get_num_nodi()}"))
        self._view._lst_result.controls.append(ft.Text(f"Numero di archi: {self._model.get_num_archi()}"))
        self._view._btnUtentiConnessi.disabled = False  # il grafo c'e': attivo il pulsante
        self._view._ddUtente.disabled = False  # attivo anche gli elementi del punto 2
        self._view._txtL.disabled = False
        self._view._btnSequenza.disabled = False
        self._view.update_page()

    def handler_utenti_connessi(self, e):
        self._view._lst_result.controls.clear()
        for u, strength in self._model.get_utenti_connessi():
            self._view._lst_result.controls.append(ft.Text(f"{u} - strength: {strength}"))
        self._view.update_page()


