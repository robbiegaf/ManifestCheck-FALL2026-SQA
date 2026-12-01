'''
Akond Rahman 
April 30, 2022 
Test Utilities for Parsing 
'''

import unittest 
import testConstants 
import parser

class TestParsing( unittest.TestCase ):

    def testKeyExtraction(self):     
        oracle_value = 4 
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        self.assertEqual(oracle_value, len(yaml_as_dict) ,  testConstants._common_error_string + str(oracle_value)  )   
                    
    def testKeyPathLength(self):     
        oracle_value = 9 
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        key_lis      = parser.keyMiner( yaml_as_dict, testConstants._value_for_key )
        self.assertEqual(oracle_value, len(key_lis) ,  testConstants._common_error_string + str(oracle_value)  )   

    def testKeyPath1(self):     
        oracle_value = testConstants._spec_kw 
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        key_lis      = parser.keyMiner( yaml_as_dict, testConstants._value_for_key )
        self.assertEqual(oracle_value, key_lis[0] ,  testConstants._common_error_string + oracle_value  )   

    def testKeyPath2(self):     
        oracle_value = testConstants._mount_path_kw 
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        key_lis      = parser.keyMiner( yaml_as_dict, testConstants._value_for_key )
        self.assertEqual(oracle_value, key_lis[-2] ,  testConstants._common_error_string + oracle_value  )         

    def testKeyCount(self):     
        oracle_value = 226 
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        key_lis      = [] 
        parser.getKeyRecursively  ( yaml_as_dict, key_lis )
        self.assertEqual(oracle_value, len(key_lis) ,  testConstants._common_error_string + str(oracle_value)  )                     

    def testValueCount(self):     
        oracle_value = 151 
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        key_lis      = list( parser.getValuesRecursively  ( yaml_as_dict ) )
        self.assertEqual(oracle_value, len(key_lis) ,  testConstants._common_error_string + str(oracle_value)  )    

    def testK8SYAMLValidity1(self):     
        self.assertTrue( parser.checkIfValidK8SYaml(testConstants._valid_test_yaml) , testConstants._common_error_string + testConstants._true_kw )

    def testK8SYAMLValidity2(self):     
        self.assertFalse( parser.checkIfValidK8SYaml(testConstants._invalid_test_yaml1), testConstants._common_error_string + testConstants._false_kw )
    
    def testK8SYAMLValidity3(self):     
        self.assertFalse( parser.checkIfValidK8SYaml(testConstants._invalid_test_yaml2), testConstants._common_error_string + testConstants._false_kw )

    def testK8SYAMLValidity4(self):     
        self.assertFalse( parser.checkIfValidK8SYaml(testConstants._invalid_test_yaml3), testConstants._common_error_string + testConstants._false_kw )

    def testK8SYAMLValidity5(self):     
        self.assertFalse( parser.checkIfValidK8SYaml(testConstants._invalid_test_yaml4), testConstants._common_error_string + testConstants._false_kw )

    def testK8SYAMLValidity6(self):     
        self.assertFalse( parser.checkIfValidK8SYaml(testConstants._invalid_test_yaml5 ), testConstants._common_error_string + testConstants._false_kw )

    def testK8SYAMLValidity7(self):     
        self.assertFalse( parser.checkIfValidK8SYaml(testConstants._invalid_test_yaml6 ), testConstants._common_error_string + testConstants._false_kw )
    
    def testK8SYAMLValidity8(self):     
        self.assertFalse( parser.checkIfValidK8SYaml(testConstants._invalid_test_yaml7 ), testConstants._common_error_string + testConstants._false_kw )

    def testK8SYAMLValidity9(self):     
        self.assertFalse( parser.checkIfValidK8SYaml(testConstants._invalid_test_yaml8 ), testConstants._common_error_string + testConstants._false_kw )

    def testValueFromKey1(self):     
        oracle_value = 53
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        temp_list    = []
        parser.getValsFromKey(yaml_as_dict, testConstants._name_kw , temp_list  )
        self.assertEqual(oracle_value, len(temp_list) ,  testConstants._common_error_string + str(oracle_value)  )    

    def testValueFromKey2(self):     
        oracle_value = 15
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        temp_list    = []
        parser.getValsFromKey(yaml_as_dict, testConstants._mount_path_kw , temp_list  )
        self.assertEqual(oracle_value, len(temp_list) ,  testConstants._common_error_string + str(oracle_value)  )    

    def testValueFromKey3(self):     
        oracle_value = 1
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        temp_list    = []
        parser.getValsFromKey(yaml_as_dict, testConstants._privilege_kw  , temp_list  )
        self.assertEqual(oracle_value, len(temp_list) ,  testConstants._common_error_string + str(oracle_value)  )  
              
    def testValueFromKey4(self):     
        oracle_value = 2
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        temp_list    = []
        parser.getValsFromKey(yaml_as_dict, testConstants._delay_kw , temp_list  )
        self.assertEqual(oracle_value, len(temp_list) ,  testConstants._common_error_string + str(oracle_value)  )  

    def testValueFromKey5(self):     
        oracle_value = 10
        scriptName   = testConstants._test_yaml
        dict_as_list = parser.loadMultiYAML( scriptName )
        yaml_as_dict = parser.getSingleDict4MultiDocs( dict_as_list )        
        temp_list    = []
        parser.getValsFromKey(yaml_as_dict, testConstants._key_kw , temp_list  )
        self.assertEqual(oracle_value, len(temp_list) ,  testConstants._common_error_string + str(oracle_value)  )  


class TestParseMultidocs( unittest.TestCase ):

    def testMultidocV1(self):     
        oracle_value = 2
        scriptName   = testConstants.multi_doc_script1
        dict_as_list = parser.loadMultiYAML( scriptName )
        self.assertEqual(oracle_value, len(dict_as_list) ,  testConstants._common_error_string + str(oracle_value)  )   

    def testMultidocV2(self):     
        oracle_value = 6
        scriptName   = testConstants.multi_doc_script2
        dict_as_list = parser.loadMultiYAML( scriptName )
        self.assertEqual(oracle_value, len(dict_as_list) ,  testConstants._common_error_string + str(oracle_value)  )   

    def testMultidoc2SingleDic(self):     
        oracle_value = 24
        scriptName   = testConstants.multi_doc_script2
        dict_as_list = parser.loadMultiYAML( scriptName )
        single_dict  = parser.getSingleDict4MultiDocs( dict_as_list )
        #print(single_dict.keys())
        self.assertEqual(oracle_value, len(list(  single_dict.keys()) ),  testConstants._common_error_string + str(oracle_value)  )   

if __name__ == '__main__':
    unittest.main()
