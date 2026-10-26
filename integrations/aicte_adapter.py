"""Portal integration boundary. Local mock operations never send network requests."""
from typing import Protocol
from backend import db,service

class AICTEPortal(Protocol):
    def list_applications(self)->list[dict]:...
    def get_application(self,application_id:str)->dict:...
    def get_approved_institution_record(self,institution_id:str)->list[dict]:...
    def get_ter_payment_status(self,institution_id:str)->dict:...
    def push_validation_report(self,application_id:str,report:dict)->dict:...
    def request_additional_information(self,application_id:str,reason:str)->dict:...

class MockAICTEPortal:
    source='MOCK_AICTE_PORTAL'
    def list_applications(self):return db.all_items('applications')
    def get_application(self,application_id):
        a=db.get('applications',application_id)
        if not a:raise LookupError('Synthetic application not found')
        return service.detail(a)
    def get_approved_institution_record(self,institution_id):return db.all_items('records',institution_id=institution_id)
    def get_ter_payment_status(self,institution_id):
        records=self.get_approved_institution_record(institution_id)
        return {'source':self.source,'status':records[0]['ter_payment_status'] if records else 'NOT_VERIFIABLE_WITH_AVAILABLE_EVIDENCE','live_or_mock':'MOCK'}
    def push_validation_report(self,application_id,report):
        self.get_application(application_id);db.audit('mock-portal-adapter','portal.report.recorded',application_id,report=report,source=self.source)
        return {'source':self.source,'status':'RECORDED_LOCALLY','sent_to_aicte':False}
    def request_additional_information(self,application_id,reason):
        self.get_application(application_id);db.audit('mock-portal-adapter','portal.clarification.recorded',application_id,reason=reason,source=self.source)
        return {'source':self.source,'status':'RECORDED_LOCALLY','external_message_sent':False}

class AuthorizedAICTEPortal:
    def __getattr__(self,name):
        raise PermissionError('Real portal adapter disabled: approved endpoints, credentials, processing agreement, scope and consent required')
