from backend.processing import parse_fields,heading_class,canonical_value,declared_revision
import pytest

def segment(text,y=.2,x=.1,right=.9,page=1):return {"text":text,"bbox_norm":[x,y,right,y+.02],"page":page,"engine":"EMBEDDED_TEXT","confidence":None}

@pytest.mark.parametrize('shown,expected',[('31/08/2027','2027-08-31'),('31-08-2027','2027-08-31'),('31 Aug 2027','2027-08-31'),('31August2027','2027-08-31'),('2027-08-31','2027-08-31')])
def test_explicit_date_forms_keep_raw_source(shown,expected):
    source=segment('Valid through: '+shown);field=parse_fields([source])[0]
    assert field['value']==shown;assert field['normalized_value']==expected;assert field['bbox_norm']==source['bbox_norm']

def test_invalid_date_is_not_invented():assert canonical_value('valid_through','2027-02-30')=='2027-02-30'

def test_numeric_groups_are_unambiguous():
    assert canonical_value('approved_intake','1,200')==1200
    with pytest.raises(ValueError):canonical_value('approved_intake','1,20')
    assert not parse_fields([segment('Approved intake: 1,20')])

def test_label_and_value_columns_join_only_same_physical_line():
    sources=[segment('Institution name:',.2,.1,.3),segment('Fictional East Institute',.2,.5,.9),segment('Programme:',.3,.1,.3),segment('Civil Engineering',.3,.5,.9)]
    fields={f['field_key']:f for f in parse_fields(sources)}
    assert fields['institution_name']['value']=='Fictional East Institute'
    assert fields['institution_name']['bbox_norm']==sources[1]['bbox_norm']
    assert fields['programme']['value']=='Civil Engineering'

def test_two_pages_never_form_one_field():
    assert parse_fields([segment('Institution name:',page=1),segment('Fictional Other Institute',page=2)])==[]

def test_body_quote_cannot_become_document_class():
    assert heading_class([segment('AFFIDAVIT',y=.7)])=='UNKNOWN'
    assert heading_class([segment('NOOBJECTIONCERTIFICATE',y=.1)])=='NOC'
    assert heading_class([segment('Training uses AFFIDAVIT examples',y=.1)])=='UNKNOWN'

def test_explicit_revision_keeps_benign_quotations_separate():
    assert declared_revision(segment('CORRECTION PENDING - issuer confirmation requested.'),'CORRECTION PENDING')
    assert not declared_revision(segment('This is not a MODIFIED COPY'),'MODIFIED COPY')
    assert not declared_revision(segment('Training note: the phrase MODIFIED COPY is an example only.'),'MODIFIED COPY')

def test_identifier_spacing_is_not_character_guessing():
    fields=parse_fields([segment('Permanent ID: SYN - UNIT - O01')]);assert fields[0]['normalized_value']=='SYN-UNIT-O01'
    assert fields[0]['value']=='SYN - UNIT - O01'  # preserve O rather than guessing zero


def test_slanted_same_row_columns_use_measured_ocr_geometry():
    def slanted(text,x0,x1,y):
        slope=-.025;top_left=y+slope*x0;top_right=y+slope*x1
        return {"text":text,"bbox_norm":[x0,min(top_left,top_right),x1,max(top_left,top_right)+.02],"quad_norm":[[x0,top_left],[x1,top_right],[x1,top_right+.02],[x0,top_left+.02]],"page":1,"engine":"RAPIDOCR_ONNX","confidence":.95}
    label=slanted('Reference:',.08,.23,.4);value=slanted('SYN-UNIT-REF-07',.5,.8,.4)
    f=parse_fields([label,value])[0]
    assert f['field_key']=='reference';assert f['normalized_value']=='SYN-UNIT-REF-07';assert f['bbox_norm']==value['bbox_norm']

def test_revision_ocr_spacing_is_not_a_new_forgery_claim():
    assert declared_revision(segment('CORRECTIONPENDING-issuerconfirmationrequested'),'CORRECTION PENDING')
    assert not declared_revision(segment('ThisisnotaMODIFIEDCOPY'),'MODIFIED COPY')
    assert not declared_revision(segment('Trainingnote:thephraseMODIFIEDCOPYisanexampleonly'),'MODIFIED COPY')
