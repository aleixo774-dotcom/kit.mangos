"""Gera assets/ia/mangos-prompt-ia.txt e assets/ia/mangos-marca.json a partir de tools/marca_ia.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import marca_ia
print("gerado em", marca_ia.escrever(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
