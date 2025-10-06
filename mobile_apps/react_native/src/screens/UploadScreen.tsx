import React, {useState} from 'react';
import {
  View,
  Text,
  StyleSheet,
  TouchableOpacity,
  Alert,
  SafeAreaView,
} from 'react-native';
import Icon from 'react-native-vector-icons/MaterialIcons';
import {useNavigation} from '@react-navigation/native';
import {StackNavigationProp} from '@react-navigation/stack';
import {RootStackParamList} from '../types/navigation';

type UploadScreenNavigationProp = StackNavigationProp<RootStackParamList>;

const UploadScreen: React.FC = () => {
  const navigation = useNavigation<UploadScreenNavigationProp>();
  const [selectedFile, setSelectedFile] = useState<string | null>(null);

  const pickDocument = () => {
    // Simulate file picker
    Alert.alert('File Picker', 'File picker would open here');
    setSelectedFile('sample_syllabus.pdf');
  };

  const handleUpload = () => {
    if (selectedFile) {
      Alert.alert('Upload Success', `Uploaded: ${selectedFile}`);
    } else {
      Alert.alert('No File', 'Please select a file first');
    }
  };

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.header}>
        <TouchableOpacity onPress={() => navigation.goBack()}>
          <Icon name="arrow-back" size={24} color="#333" />
        </TouchableOpacity>
        <Text style={styles.title}>Upload Syllabus</Text>
        <View style={{width: 24}} />
      </View>

      <View style={styles.content}>
        <View style={styles.uploadArea}>
          <Icon name="cloud-upload" size={64} color="#2196F3" />
          <Text style={styles.uploadText}>Upload your syllabus file</Text>
          <Text style={styles.uploadSubtext}>
            Supports PDF and text files
          </Text>
        </View>

        <TouchableOpacity style={styles.pickButton} onPress={pickDocument}>
          <Icon name="attach-file" size={20} color="#fff" />
          <Text style={styles.pickButtonText}>Select File</Text>
        </TouchableOpacity>

        {selectedFile && (
          <View style={styles.fileInfo}>
            <Icon name="description" size={20} color="#4CAF50" />
            <Text style={styles.fileName}>{selectedFile}</Text>
          </View>
        )}

        <TouchableOpacity
          style={[styles.uploadButton, !selectedFile && styles.disabledButton]}
          onPress={handleUpload}
          disabled={!selectedFile}>
          <Icon name="upload" size={20} color="#fff" />
          <Text style={styles.uploadButtonText}>Upload Syllabus</Text>
        </TouchableOpacity>
      </View>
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
  uploadArea: {
    alignItems: 'center',
    padding: 40,
    backgroundColor: '#fff',
    borderRadius: 12,
    marginBottom: 20,
  },
  uploadText: {
    fontSize: 18,
    fontWeight: 'bold',
    color: '#333',
    marginTop: 16,
    marginBottom: 8,
  },
  uploadSubtext: {
    fontSize: 14,
    color: '#666',
  },
  pickButton: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: '#2196F3',
    padding: 15,
    borderRadius: 8,
    marginBottom: 20,
  },
  pickButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
    marginLeft: 8,
  },
  fileInfo: {
    flexDirection: 'row',
    alignItems: 'center',
    backgroundColor: '#e8f5e8',
    padding: 15,
    borderRadius: 8,
    marginBottom: 20,
  },
  fileName: {
    fontSize: 16,
    color: '#333',
    marginLeft: 10,
    flex: 1,
  },
  uploadButton: {
    flexDirection: 'row',
    alignItems: 'center',
    justifyContent: 'center',
    backgroundColor: '#4CAF50',
    padding: 15,
    borderRadius: 8,
  },
  disabledButton: {
    backgroundColor: '#ccc',
  },
  uploadButtonText: {
    color: '#fff',
    fontSize: 16,
    fontWeight: 'bold',
    marginLeft: 8,
  },
});

export default UploadScreen;