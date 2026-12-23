import onnx,glob
p=glob.glob('voices/en_GB*/*/*.onnx')[0]; m=onnx.load(p)
c=[n for n in m.graph.node if n.op_type=='Ceil']; print([(n.name,n.output) for n in c])
m.graph.output.append(onnx.helper.make_tensor_value_info(c[0].output[0],onnx.TensorProto.FLOAT,None)); onnx.save(m,'cori.onnx')
