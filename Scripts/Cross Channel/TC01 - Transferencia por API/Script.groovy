import com.kms.katalon.core.webservice.keyword.WSBuiltInKeywords as WS
import com.kms.katalon.core.testobject.RequestObject
import com.kms.katalon.core.testobject.TestObjectProperty
import com.kms.katalon.core.testobject.ConditionType
import com.kms.katalon.core.testobject.impl.HttpTextBodyContent
import internal.GlobalVariable

/*
 * TC01 — Journey de negocio: mover fondos por el canal API.
 *
 * Katalon es dueño de un smoke pequeno cross-channel: NO reimplementa la bateria de la API
 * (eso ya lo cubre nexo-transfer-api con sus pruebas unitarias, BDD y Postman).
 * Aqui solo se verifica que el journey funciona de punta a punta.
 */

RequestObject request = new RequestObject('crearTransferencia')
request.setRestUrl(GlobalVariable.apiBaseUrl + '/api/v1/transfers')
request.setRestRequestMethod('POST')
request.setHttpHeaderProperties([
    new TestObjectProperty('Content-Type', ConditionType.EQUALS, 'application/json'),
    new TestObjectProperty('Authorization', ConditionType.EQUALS, 'Bearer ' + GlobalVariable.apiToken)
])
request.setBodyContent(new HttpTextBodyContent(
    '{"sourceAccountId":"' + GlobalVariable.sourceAccount + '",' +
    '"destinationAccountId":"' + GlobalVariable.destinationAccount + '",' +
    '"amount":1000.00,"currency":"ARS"}'))

def response = WS.sendRequest(request)

WS.verifyResponseStatusCode(response, 201)
WS.verifyElementPropertyValue(response, 'status', 'POSTED')
