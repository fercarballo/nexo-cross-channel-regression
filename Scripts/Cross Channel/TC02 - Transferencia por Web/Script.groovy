import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.webui.keyword.WebUiBuiltInKeywords as WebUI
import internal.GlobalVariable

/*
 * TC02 — Journey de negocio: mover fondos por el canal web.
 *
 * Smoke, no regresion profunda: la regresion web exhaustiva es responsabilidad de
 * nexo-web-banking-e2e (Selenium). Aqui solo se recorre el camino feliz del canal.
 */

WebUI.openBrowser(GlobalVariable.webBaseUrl)

WebUI.setText(findTestObject('Web/login_username'), GlobalVariable.webUser)
WebUI.setText(findTestObject('Web/login_password'), GlobalVariable.webPassword)
WebUI.click(findTestObject('Web/login_button'))

WebUI.waitForElementVisible(findTestObject('Web/dashboard_welcome'), 10)
WebUI.click(findTestObject('Web/nav_transfer'))

WebUI.setText(findTestObject('Web/transfer_dest'), GlobalVariable.destinationAccount)
WebUI.setText(findTestObject('Web/transfer_amount'), '1000')
WebUI.click(findTestObject('Web/transfer_submit'))

WebUI.verifyElementVisible(findTestObject('Web/transfer_success'))

WebUI.closeBrowser()
