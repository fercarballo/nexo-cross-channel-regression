import static com.kms.katalon.core.testobject.ObjectRepository.findTestObject
import com.kms.katalon.core.mobile.keyword.MobileBuiltInKeywords as Mobile
import internal.GlobalVariable

/*
 * TC03 — Journey de negocio: consultar el saldo por el canal mobile.
 *
 * Smoke, no regresion profunda: la regresion mobile exhaustiva es responsabilidad de
 * nexo-wallet-mobile (Appium).
 */

Mobile.startApplication(GlobalVariable.mobileApp, true)

Mobile.setText(findTestObject('Mobile/username'), GlobalVariable.webUser, 10)
Mobile.setText(findTestObject('Mobile/password'), GlobalVariable.webPassword, 10)
Mobile.tap(findTestObject('Mobile/login_button'), 10)

Mobile.verifyElementExist(findTestObject('Mobile/balance'), 10)

Mobile.closeApplication()
