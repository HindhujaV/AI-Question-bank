import React, {useState} from 'react';
import {
  View,
  Text,
  StyleSheet,
  TouchableOpacity,
  TextInput,
  SafeAreaView,
  ScrollView,
} from 'react-native';
import Icon from 'react-native-vector-icons/MaterialIcons';
import {useNavigation} from '@react-navigation/native';
import {StackNavigationProp} from '@react-navigation/stack';
import {RootStackParamList} from '../types/navigation';

type PatternScreenNavigationProp = StackNavigationProp<RootStackParamList>;

const PatternScreen: React.FC = () => {
  const navigation = useNavigation<PatternScreenNavigationProp>();
  const [subjectName, setSubjectName] = useState('Computer Science');
  const [courseCode, setCourseCode] = useState('CS101');
  const [totalMarks, setTotalMarks] = useState('100');
  const [duration, setDuration] = useState('3 hours');

  const handleSave = () => {
    // Save pattern logic here
    console.log('Pattern saved:', {
      subjectName,
      courseCode,
      totalMarks,
      duration,
    });
  };

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.header}>
        <TouchableOpacity onPress={() => navigation.goBack()}>
          <Icon name="arrow-back" size={24} color="#333" />
        </TouchableOpacity>
        <Text style={styles.title}>Define Pattern</Text>
        <View style={{width: 24}} />
      </View>

      <ScrollView style={styles.content}>
        <View style={styles.formGroup}>
          <Text style={styles.label}>Subject Name</Text>
          <TextInput
            style={styles.input}
            value={subjectName}
            onChangeText={setSubjectName}
            placeholder="Enter subject name"
          />
        </View>

        <View style={styles.formGroup}>
          <Text style={styles.label}>Course Code</Text>
          <TextInput
            style={styles.input}
            value={courseCode}
            onChangeText={setCourseCode}
            placeholder="Enter course code"
          />
        </View>

        <View style={styles.formGroup}>
          <Text style={styles.label}>Total Marks</Text>
          <TextInput
            style={styles.input}
            value={totalMarks}
            onChangeText={setTotalMarks}
            placeholder="Enter total marks"
            keyboardType="numeric"
          />
        </View>

        <View style={styles.formGroup}>
          <Text style={styles.label}>Duration</Text>
          <TextInput
            style={styles.input}
            value={duration}
            onChangeText={setDuration}
            placeholder="Enter duration"
          />
        </View>

        <TouchableOpacity style={styles.saveButton} onPress={handleSave}>
          <Icon name="save" size={20} color="#fff" />
          <Text style={styles.saveButtonText}>Save Pattern</Text>
        </TouchableOpacity>
      </ScrollView>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#f5f5f5',
  },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'space-between',
    padding: 20,
    backgroundColor: '#fff',
    borderBottomWidth: 1,
    borderBottomColor: '#e0e0e0',
  },
  title: {
    fontSize: 20,
    fontWeight: 'bold',
    color: '#333',
  },
  content: {
    flex: 1,
    padding: 20,
  },
  formGroup: {
    marginBottom: 20,
  },
  label: {
    fontSize: 16,
    fontWeight: 'bold',
    color: '#333',
    marginBottom: 8,
  },
  input: {
    backgroundColor: '#fff',
    borderWidth: 1,
    borderColor: '#e0e0e0',
    borderRadius: 8,
    padding: 15,
    fontSize: 16,
  },
  saveButton: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: '#4CAF50',
    padding: 15,
    borderRadius: 8,
    marginTop: 20,
  },
  saveButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
    marginLeft: 8,
  },
});

export default PatternScreen;
