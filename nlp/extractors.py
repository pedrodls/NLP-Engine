from utils.text_utils import normalize_entity, remove_accents

def extract_entities(doc):
    """Extrai entidades nomeadas do texto"""
    entities = []
    for ent in doc.ents:
        if ent.label_ in ["PER", "PERSON"]:
            entities.append({
                "text": ent.text,
                "label": ent.label_,
                "normalized": normalize_entity(ent.text)
            })
    print(f"🔍 Entidades encontradas: {len(entities)}")
    return entities

def extract_facts(doc, matcher, entities):
    """Extrai fatos usando múltiplas estratégias"""
    facts_patterns = _extract_from_patterns(doc, matcher, entities)
    facts_simple = _extract_simple_facts(doc)
    
    all_facts = list(set(facts_patterns + facts_simple))
    print(f"✅ Fatos extraídos: {len(all_facts)}")
    
    for fact in all_facts:
        print(f"   - {fact}")
    
    return all_facts

def _extract_from_patterns(doc, matcher, entities):
    """Extrai fatos usando padrões do matcher"""
    facts = []
    matches = matcher(doc)
    
    for match_id, start, end in matches:
        pattern_name = doc.vocab.strings[match_id]
        if pattern_name.startswith("FATO"):
            span = doc[start:end]
            fact = _parse_fact_pattern(span, entities)
            if fact:
                facts.append(fact)
    
    return facts

def _parse_fact_pattern(span, entities):
    """Converte padrão de fato em formato lógico"""
    try:
        if len(span) >= 3:
            entity = span[0].text
            category = span[-1].text
            
            entity_norm = normalize_entity(entity)
            category_norm = remove_accents(category.lower())
            
            fact = f"{category_norm}({entity_norm})"
            print(f"🔍 Fato extraído: '{entity}' + '{category}' -> {fact}")
            return fact
    except Exception as e:
        print(f"❌ Erro ao parsear fato: {e}")
    
    return None

def _extract_simple_facts(doc):
    """Extrai fatos simples baseados em análise de dependência"""
    facts = []
    
    for sent in doc.sents:
        for token in sent:
            if token.lemma_ in ['ser', 'estar']:
                subject, complement = _find_subject_complement(token)
                if subject and complement:
                    subject_norm = normalize_entity(subject)
                    complement_norm = complement.lower()
                    facts.append(f"{complement_norm}({subject_norm})")
    
    return facts

def _find_subject_complement(token):
    """Encontra sujeito e complemento de um verbo"""
    subject = None
    complement = None
    
    for child in token.children:
        if child.dep_ in ['nsubj', 'nsubj:pass']:
            subject = child.text
        elif child.dep_ in ['obj', 'xcomp', 'acl', 'attr']:
            complement = child.text
    
    if not complement and token.head.pos_ == 'NOUN':
        complement = token.head.text
    
    return subject, complement